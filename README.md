# LLM-Powered Chatbot

An AI chatbot built using Python, FastAPI, Streamlit, and Google Gemini API. It supports multiple assistant roles and maintains conversation history during a chat session.

## Features

- AI-powered conversations using Google Gemini
- Multiple chatbot roles:
  - Python Tutor
  - AI/ML Tutor
  - General Assistant
- Conversation history
- Streamlit chat interface
- FastAPI backend
- Request validation using Pydantic
- Error handling and loading indicators
- Clear chat functionality

## Tech Stack

- Python
- FastAPI
- Streamlit
- Google Gemini API
- Google GenAI SDK
- Pydantic
- Requests
- Python-dotenv

## Project Structure

```text
llm_powered_chatbot/
│
├── app.py
├── main.py
├── llm.py
├── .env
├── .gitignore
└── requirements.txt
└── screenshots/
    ├── chatbot.png
    └── conversation.png
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Gurdit-code/llm-powered-chatbot.git
cd llm-powered-chatbot
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate it on Windows:

```powershell
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a `.env` file and add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

## Run the Application

Start the FastAPI backend:

```bash
python -m uvicorn main:app --reload
```

Start the Streamlit frontend in another terminal:

```bash
streamlit run app.py
```

Open the frontend at:

http://localhost:8501

## Security

Never upload your `.env` file or expose your Gemini API key publicly. Keep `.env` in `.gitignore`.

## Screenshot
chatbot interface
![general chatbot](screenshots/chatbot.png)

python_tutor
![python tutor](screenshots/python_tutor.png)
## Author

Gurditta

GitHub: https://github.com/Gurdit-code

