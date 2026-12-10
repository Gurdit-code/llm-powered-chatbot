
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from langchain_core.messages import HumanMessage, AIMessage

from llm import generate_response


# Load environment variables from .env
load_dotenv()
# Create FastAPI application
app = FastAPI()


#the structure of one chat message
# user_send_message -- chat_request -- chatmessage-- ai--response 
class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1, max_length=5000)


# Define the structure of the API request
class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1, max_length=50)
    role: str = "Python Tutor"


# Instruction for different chatbot roles
ROLE_INSTRUCTIONS = {
    "Python Tutor": (
        "You are a friendly Python tutor. "
        "Explain code step by step using simple language and examples."),

    "AI/ML Tutor": (
        "You are an AI and machine learning tutor. "
        "Explain concepts clearly with practical examples."),

    "General Assistant": (
        "You are a helpful assistant. "
        "Give clear, accurate and easy-to-understand answers.")}


# chat APi endpoint
@app.post("/chat")
def chat(request: ChatRequest):

    # Convert chat messages into LangChain message objects
    messages = []

    for message in request.messages:
        if message.role == "user":
            messages.append(
                HumanMessage(content=message.content))
        else:
            messages.append(AIMessage(content=message.content))

    # Select instructions based on the chosen chatbot role
    system_instruction = ROLE_INSTRUCTIONS.get(request.role,
        ROLE_INSTRUCTIONS["Python Tutor"])

    try:
        # Generate a response using LangChain and Gemini
        answer = generate_response(messages,
            system_instruction)

        # Check whether Gemini returned an empty response
        if not answer:
            raise HTTPException(status_code=502,
                detail="Gemini returned an empty response.")

        # Send the answer back to Streamlit
        return {"reply": answer}

    except HTTPException:
        raise

    except Exception as e:
        # Print the actual error in the backend terminal
        print(f"Gemini API error: {e}")
        error = str(e)

        # handle timeout error
        if "504" in error or "DEADLINE_EXCEEDED" in error:
            raise HTTPException(status_code=504,
                detail="Gemini request timed out. Please try again later.")

        # Handle temporary Gemini service errors
        if "503" in error or "UNAVAILABLE" in error:
            raise HTTPException(status_code=503,
                detail="Gemini is temporarily unavailable.")

        # Handle other unexpected errors
        raise HTTPException(status_code=500,
            detail="Something went wrong while generating the response.")
