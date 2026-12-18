
import os
import json
import uuid
import streamlit as st
from google import genai
from google.genai import types
from dotenv import load_dotenv


# Configuration
st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="wide"
)

# Load environment variables
load_dotenv()

# Get API key and model from .env
api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

# Get values from Streamlit Cloud Secrets
try:
    api_key = st.secrets.get("GEMINI_API_KEY", api_key)
    model = st.secrets.get("GEMINI_MODEL", model)
except Exception:
    pass

# Validate configuration
if not api_key or not model:
    st.error("Please configure GEMINI_API_KEY and GEMINI_MODEL in Streamlit Secrets.")
    st.stop()

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Load all chat sessions
HISTORY_FILE = "chat_history.json"
def load_data():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if isinstance(data, list):
            data = {
                "active_session_id": None,
                "sessions": {}
            }

        return data

    except (FileNotFoundError, json.JSONDecodeError):
        return {
            "active_session_id": None,
            "sessions": {}
        }


# Save all chat sessions
def save_data():
    with open(HISTORY_FILE, "w", encoding="utf-8") as file:
        json.dump(
            st.session_state.chat_data,
            file,
            ensure_ascii=False,
            indent=4
        )


# Create a new chat
def create_chat():
    chat_id = uuid.uuid4().hex[:8]

    st.session_state.chat_data["sessions"][chat_id] = {
        "title": "New Chat",
        "messages": []
    }

    st.session_state.chat_data["active_session_id"] = chat_id


# Rename Chat Dialog
@st.dialog("✏️ Rename Chat")
def rename_chat_dialog(chat_id):
    chat = st.session_state.chat_data["sessions"][chat_id]

    new_name = st.text_input(
        "Enter new chat name",
        value=chat["title"],
        key="dialog_rename_" + chat_id
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Save", use_container_width=True):
            if new_name.strip():
                chat["title"] = new_name.strip()
                save_data()

                st.session_state.pop("dialog_chat_id", None)
                st.session_state.pop("dialog_action", None)

                st.rerun()
            else:
                st.warning("Chat name cannot be empty.")

    with col2:
        if st.button("Cancel", use_container_width=True):
            st.session_state.pop("dialog_chat_id", None)
            st.session_state.pop("dialog_action", None)
            st.rerun()


# Delete Chat Dialog
@st.dialog("🗑️ Delete Chat")
def delete_chat_dialog(chat_id):
    chat = st.session_state.chat_data["sessions"][chat_id]

    st.write(f"Are you sure you want to delete '{chat['title']}'?")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Yes, Delete", use_container_width=True):
            sessions = st.session_state.chat_data["sessions"]

            del sessions[chat_id]

            if st.session_state.chat_data["active_session_id"] == chat_id:
                if sessions:
                    st.session_state.chat_data["active_session_id"] = next(
                        reversed(sessions)
                    )
                else:
                    create_chat()

            st.session_state.pop("dialog_chat_id", None)
            st.session_state.pop("dialog_action", None)

            save_data()
            st.rerun()

    with col2:
        if st.button("Cancel", use_container_width=True):
            st.session_state.pop("dialog_chat_id", None)
            st.session_state.pop("dialog_action", None)
            st.rerun()


# Initialize data
if "chat_data" not in st.session_state:
    st.session_state.chat_data = load_data()

if "open_menu" not in st.session_state:
    st.session_state.open_menu = None

# Create first chat if none exists
if not st.session_state.chat_data["sessions"]:
    create_chat()

# Validate active chat
# Start with a new chat on every fresh app run
if "app_started" not in st.session_state:
    create_chat()
    st.session_state.app_started = True

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #FAFAFF;
}

h1 {
    color: #34304A;
}

[data-testid="stSidebar"] {
    background-color: #F1EFFB;
}

[data-testid="stChatMessage"] {
    border-radius: 15px;
    padding: 12px;
}
</style>
""", unsafe_allow_html=True)


# SIDEBAR
with st.sidebar:

    st.title("🤖 My AI Chatbot")
    st.caption("Your Personal AI Workspace")
    st.divider()

    # New Chat
    if st.button("➕ New Chat", use_container_width=True):
        create_chat()
        st.rerun()

    st.subheader("💬 Chat History")

    sessions = st.session_state.chat_data["sessions"]

    # Chat History Loop
    for chat_id, chat in reversed(list(sessions.items())):

        # Hide empty chats
        if not chat["messages"]:
            continue

        name_col, menu_col = st.columns([0.82, 0.18])

        # Open selected chat
        with name_col:
            if st.button(
                "💬 " + chat["title"],
                key="chat_" + chat_id,
                use_container_width=True
            ):
                st.session_state.chat_data["active_session_id"] = chat_id
                st.session_state.open_menu = None
                save_data()
                st.rerun()

        # Three dots menu
        with menu_col:
            if st.button(
                "⋮",
                key="menu_" + chat_id,
                help="Chat options"
            ):
                if st.session_state.open_menu == chat_id:
                    st.session_state.open_menu = None
                else:
                    st.session_state.open_menu = chat_id

        # Rename and Delete options
        if st.session_state.open_menu == chat_id:

            with st.container(border=True):

                if st.button(
                    "✏️ Rename",
                    key="rename_" + chat_id,
                    use_container_width=True
                ):
                    st.session_state["dialog_chat_id"] = chat_id
                    st.session_state["dialog_action"] = "rename"
                    st.session_state.open_menu = None
                    st.rerun()

                if st.button(
                    "🗑️ Delete",
                    key="delete_" + chat_id,
                    use_container_width=True
                ):
                    st.session_state["dialog_chat_id"] = chat_id
                    st.session_state["dialog_action"] = "delete"
                    st.session_state.open_menu = None
                    st.rerun()

    st.divider()


# Open selected dialog
dialog_id = st.session_state.get("dialog_chat_id")
dialog_action = st.session_state.get("dialog_action")

if dialog_id in st.session_state.chat_data["sessions"]:

    if dialog_action == "rename":
        rename_chat_dialog(dialog_id)

    elif dialog_action == "delete":
        delete_chat_dialog(dialog_id)


# Default Language Instructions

system_instruction = """
You are a helpful, intelligent and multilingual AI assistant.

LANGUAGE RULES:

1. Your default response language must always be English.

2. If the user explicitly asks you to respond in another
   language, respond in that requested language.

3. Support ANY language requested by the user, not just
   English, Marathi or Hindi.

4. Examples of supported languages include Marathi, Hindi,
   Gujarati, Tamil, Telugu, Bengali, Punjabi, French, German,
   Spanish, Japanese, Chinese and many more.

5. If the user writes in another language without explicitly
   requesting a language change, continue responding in English.

6. Once the user requests a language, continue using that
   language until the user requests another language.

7. If the user says "Speak in Marathi", "Reply in Hindi",
   "Answer in French" or any similar instruction,
   follow that language preference.

8. Keep answers clear, accurate and easy to understand.

9. Never restrict the user to a predefined list of languages.
"""

# Current chat
active_id = st.session_state.chat_data["active_session_id"]
current_chat = st.session_state.chat_data["sessions"][active_id]
messages = current_chat["messages"]


# MAIN INTERFACE
st.title("🤖 My AI Chatbot")
st.divider()

st.caption("Current conversation: " + current_chat["title"])




# Display messages with custom alignment

for msg in messages:

    if msg["role"] == "user":
        st.markdown(
            f"""
            <div style="
                display: flex;
                justify-content: flex-end;
                margin: 12px 0;
            ">
                <div style="
                    background-color: #DCD5F5;
                    color: #242038;
                    padding: 12px 18px;
                    border-radius: 18px 18px 3px 18px;
                    max-width: 65%;
                    overflow-wrap: anywhere;
                ">
                    {msg["content"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    else:
        st.markdown(
            f"""
            <div style="
                display: flex;
                justify-content: flex-start;
                margin: 12px 0;
            ">
                <div style="
                    background-color: #F0EFF5;
                    color: #242038;
                    padding: 12px 18px;
                    border-radius: 18px 18px 18px 3px;
                    max-width: 65%;
                    overflow-wrap: anywhere;
                ">
                    {msg["content"]}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )



# User input
if prompt := st.chat_input("Ask me anything..."):

    messages.append({
        "role": "user",
        "content": prompt
    })

    if current_chat["title"] == "New Chat":
        current_chat["title"] = prompt[:35]

    save_data()

    # Generate Gemini response
    try:
        history = []

        for msg in messages[-12:]:
            history.append({
                "role": (
                    "user" if msg["role"] == "user"
                    else "model"
                ),
                "parts": [{"text": msg["content"]}]
            })

        with st.spinner("Gemini is thinking..."):

            response = client.models.generate_content(
                model=model,
                contents=history,
                config=types.GenerateContentConfig(
                    system_instruction=system_instruction
                )
            )

            answer = response.text

            if not answer:
                answer = "Sorry, no response generated."

        messages.append({
            "role": "assistant",
            "content": answer
        })

        save_data()

        # Refresh to display both messages with custom alignment
        st.rerun()

    except Exception as e:
        messages.pop()
        save_data()
        st.error(f"Gemini API Error: {e}")
