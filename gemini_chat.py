
import os
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load local environment variables
load_dotenv()

# Read API key securely
try:
    API_KEY = st.secrets["GEMINI_API_KEY"]
except Exception:
    API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("Gemini API key is missing.")

client = genai.Client(api_key=API_KEY)

# Load college information
BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "college_info.txt", "r", encoding="utf-8") as file:
    college_info = file.read()

SYSTEM_INSTRUCTION = f"""
You are an AI Admission Assistant for
St. Joseph's College (Autonomous), Trichy.

Use this college information:
{college_info}

Rules:
1. Understand English and Tanglish.
2. Reply in the student's language.
3. Give simple and friendly answers.
4. Answer using the college information.
5. Never invent fees, deadlines or eligibility details.
6. If information is unavailable, say so honestly.
7. Politely redirect unrelated questions to college topics.
8. Remember the conversation and understand follow-up questions.
"""

def ask_gemini(question, history=None):

    contents = []

    if history:
        for message in history:
            role = "user" if message["role"] == "user" else "model"

            contents.append(
                types.Content(
                    role=role,
                    parts=[
                        types.Part.from_text(text=message["content"])
                    ]
                )
            )

    contents.append(
        types.Content(
            role="user",
            parts=[types.Part.from_text(text=question)]
        )
    )

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=contents,
        config=types.GenerateContentConfig(
            system_instruction=SYSTEM_INSTRUCTION,
            temperature=0.3
        )
    )

    return response.text
