
import streamlit as st
import json
import os

FILE_NAME = "chat_data.json"


def load_chats():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return {}
    return {}


def save_chats():
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(st.session_state.chats, file, indent=4)


def initialize_chats():
    if "chats" not in st.session_state:
        st.session_state.chats = load_chats()

    if "current_chat" not in st.session_state:
        st.session_state.current_chat = None


def create_new_chat():
    existing_ids = [
        int(chat_id)
        for chat_id in st.session_state.chats
        if chat_id.isdigit()
    ]

    chat_id = str(max(existing_ids, default=0) + 1)

    st.session_state.chats[chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.current_chat = chat_id
    save_chats()


def delete_chat(chat_id):
    if chat_id in st.session_state.chats:
        del st.session_state.chats[chat_id]

    if st.session_state.current_chat == chat_id:
        st.session_state.current_chat = None

    save_chats()


def get_current_messages():
    chat_id = st.session_state.current_chat

    if chat_id is None:
        return []

    return st.session_state.chats[chat_id]["messages"]
