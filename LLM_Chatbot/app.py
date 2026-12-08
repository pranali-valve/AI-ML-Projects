
import os
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv
import json

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")


# Chat History File
HISTORY_FILE = "chat_history.json"

# Load Chat History
def load_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

# Save Chat History
def save_history(messages):
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(messages, file, ensure_ascii=False, indent=4)

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖"
)

# Custom CSS
st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #FAFAFF;
}

/* Main heading */
h1 {
    color: #34304A;
    font-weight: 750;
}

/* Subtitle */
.main p {
    color: #77758A;
}

/* Chat message boxes */
[data-testid="stChatMessage"] {
    background-color: #F0EEFA;
    border-radius: 15px;
    padding: 15px;
    margin-bottom: 12px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #F1EFFB;
}

/* Chat input */
[data-testid="stChatInput"] {
    border-radius: 14px;
}

/* Buttons */
.stButton button {
    border-radius: 10px;
    border: 1px solid #D8D2F0;
}

/* Hide footer */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)

# Check API key
if not api_key:
    st.error("Gemini API Key not found. Check your .env file.")
    st.stop()

# Connect to Gemini
client = genai.Client(api_key=api_key)


st.title("🤖 My AI Chatbot")

st.markdown(
    "Your Personal AI Assistant"
)

st.divider()


# Chatbot Settings
st.sidebar.title("🤖 AI Assistant")
st.sidebar.caption("Personal AI Workspace")

st.sidebar.divider()

st.sidebar.subheader("⚙️ Chat Settings")

personality = st.sidebar.selectbox(
    "Choose Personality",
    ["Friendly Assistant", "Professional Assistant", "Teacher"]
)

language = st.sidebar.selectbox(
    "Choose Language",
    ["Marathi", "English", "Marathi + English"]
)

# Personality instructions
personality_prompts = {
    "Friendly Assistant": "You are a friendly and helpful assistant.",
    "Professional Assistant": "You are a professional AI assistant. Give clear and formal answers.",
    "Teacher": "You are a patient teacher. Explain every topic step by step with simple examples."
}

# Language instructions
language_prompts = {
    "Marathi": "Always answer in Marathi.",
    "English": "Always answer in English.",
    "Marathi + English": "Explain in a natural mix of Marathi and English."
}

system_instruction = (
    personality_prompts[personality]
    + " "
    + language_prompts[language]
)

# Store chat history
if "messages" not in st.session_state:
    st.session_state.messages = load_history()

# New Chat Button
if st.sidebar.button("➕ New Chat"):
    st.session_state.messages = []
    st.rerun()

# Clear Chat Button
if st.sidebar.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    save_history([])
    st.rerun()

# Display old messages
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Ask me anything..."):

    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    save_history(st.session_state.messages) 

    with st.chat_message("assistant"):
        with st.spinner("Gemini is thinking..."):

            try:
                # Convert chat history into Gemini format
                history = []

                for msg in st.session_state.messages[-12:]:
                    history.append({
                        "role": (
                            "user" if msg["role"] == "user"
                            else "model"
                        ),
                        "parts": [{"text": msg["content"]}]
                    })

                response = client.models.generate_content(
                    model=model,
                    contents=history,
                   config=types.GenerateContentConfig(
                    system_instruction=system_instruction
                ))


                answer = response.text

                if not answer:
                    answer = "Sorry, I could not generate a response."

                st.markdown(answer)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

                save_history(st.session_state.messages)

            except Exception as e:
                st.error(f"Gemini API Error: {e}")
                st.session_state.messages.pop()

            save_history(st.session_state.messages)
