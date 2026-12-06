
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import Literal
from fastapi import FastAPI, HTTPException


load_dotenv()

from llm import generate_response

app = FastAPI()


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=5000)


class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=50)
    role: str = "Python Tutor"


ROLE_INSTRUCTIONS = {
    "Python Tutor": "You are a Python tutor. Explain code step by step.",
    "AI/ML Tutor": "You are an AI/ML tutor. Explain concepts with practical examples.",
    "General Assistant": "You are a helpful general-purpose assistant."
}


@app.post("/chat")
def chat(request: ChatRequest):

    # Convert conversation history into text
    conversation = ""

    for message in request.messages:
        conversation += f"{message.role}: {message.content}\n"

    # Get instruction for selected chatbot role
    system_instruction = ROLE_INSTRUCTIONS.get(
        request.role,
        ROLE_INSTRUCTIONS["Python Tutor"]
    )

    # Generate Gemini response using llm.py
    try:
        answer = generate_response(conversation, system_instruction)

    except Exception as e:
        raise HTTPException(status_code=500,
            detail = "Failed to generate AI response")