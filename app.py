
import streamlit as st
from gemini_chat import ask_gemini
from chat_history import (
    initialize_chats,
    create_new_chat,
    get_current_messages,
    save_chats,
    delete_chat
)

st.set_page_config(
    page_title="St. Joseph's College AI",
    page_icon="🎓",
    layout="wide"
)

# Initialize chats
initialize_chats()

if (
    not st.session_state.chats
    or st.session_state.current_chat not in st.session_state.chats
):
    create_new_chat()

# Sidebar
with st.sidebar:
    st.title("🎓 SJC AI Assistant")

    if st.button("＋ New Chat", use_container_width=True):
        create_new_chat()
        st.rerun()

    st.divider()
    st.subheader("Chat History")

    for chat_id, chat in list(st.session_state.chats.items()):
        col1, col2 = st.columns([4, 1])

        with col1:
            if st.button(
                chat["title"],
                key=f"chat_{chat_id}",
                use_container_width=True
            ):
                st.session_state.current_chat = chat_id
                st.rerun()

        with col2:
            if st.button("🗑️", key=f"delete_{chat_id}"):
                delete_chat(chat_id)
                st.rerun()

    st.divider()
    st.caption("St. Joseph's College, Trichy")

# Main screen
st.title("🎓 St. Joseph's College")
st.caption("Your AI Admission Assistant")

# Current conversation
messages = get_current_messages()

# Display previous messages
for message in messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask me anything...")

if question:
    with st.chat_message("user"):
        st.write(question)

    history = messages.copy()

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = ask_gemini(question, history)
                st.write(answer)

                if len(messages) == 0:
                    st.session_state.chats[
                        st.session_state.current_chat
                    ]["title"] = question[:30]

                messages.append({
                    "role": "user",
                    "content": question
                })

                messages.append({
                    "role": "assistant",
                    "content": answer
                })

                save_chats()

            except Exception as e:
                st.error(f"Error: {e}")
