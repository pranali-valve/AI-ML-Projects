# 🤖 My AI Chatbot

### Your Personal AI-Powered Chat Assistant

An intelligent and interactive AI chatbot built using **Python, Streamlit, and Google Gemini API**. It provides AI-powered conversations with a clean user interface, chat history management, and multilingual support.

---

## 📈 Main-Interface Preview

![LLM_Chatbot](Images/main-interface.png)

## 🌟 Project Overview

My AI Chatbot is a web-based conversational AI application powered by Google's Gemini model.

The application allows users to interact with AI, manage multiple conversations, revisit previous chats, and receive responses in different languages.

The main goal of this project is to build a simple, user-friendly, and intelligent chatbot application using modern AI technologies.

## ✨ Features

- **AI-Powered Conversations:** Get intelligent responses using Google Gemini API.
- **Multiple Chat Sessions:** Create and manage separate conversations.
- **Chat History:** Save and revisit previous conversations.
- **Rename Chats:** Give custom names to conversations.
- **Delete Chats:** Remove unwanted conversations.
- **Clear Current Chat:** Start a fresh conversation.
- **Multilingual Support:** Communicate in different languages.
- **Custom Chat Interface:** User messages appear on the right and AI responses on the left.
- **Persistent Local History:** Store conversations using JSON files.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| Streamlit | Web Application Framework |
| Google Gemini API | AI Response Generation |
| Google GenAI SDK | Gemini API Integration |
| JSON | Chat History Storage |
| Python-dotenv | Environment Variable Management |

## 📂 Project Structure

```text
Gemini-Chatbot/
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
├── chat_history.json
│
└── README.md
```

## 🔐 API Configuration

This application uses the Google Gemini API to generate AI responses.

For cloud deployment, configure the following values in Streamlit Community Cloud Secrets:

```toml
GEMINI_API_KEY = "your_api_key"
GEMINI_MODEL = "your_model_name"
```

## 🚀 Deployment

The application can be deployed using **Streamlit Community Cloud**.

Deployment steps:

1. Push the project code to GitHub.
2. Open Streamlit Community Cloud.
3. Connect your GitHub account.
4. Select the project repository.
5. Set `app.py` as the main file.
6. Configure API credentials in Secrets.
7. Deploy the application.

Deployment: https://ai-ml-projects-lgjg2bvtnv3r7fdnae9cv8.streamlit.app/

## 🔮 Future Improvements

- Search Chat History
- Copy AI Responses
- Regenerate AI Responses
- Edit User Messages
- Real-Time Streaming Responses
- Export Conversations as PDF or TXT
- Database Integration
- Improved Responsive UI

## 👩‍💻 Author

**Pranali Valve**

AI/ML Enthusiast & Developer

Interested in Artificial Intelligence, Machine Learning, and building practical AI-powered applications.

---

⭐ If you find this project interesting, consider giving it a star!

**Built with Python, Streamlit & Google Gemini API.**