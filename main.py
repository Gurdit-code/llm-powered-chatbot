
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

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
    "Python Tutor": (
        "You are a friendly Python tutor. "
        "Explain code step by step using simple language and examples."
    ),
    "AI/ML Tutor": (
        "You are an AI and machine learning tutor. "
        "Explain concepts clearly with practical examples."
    ),
    "General Assistant": (
        "You are a helpful assistant. "
        "Give clear, accurate and easy-to-understand answers."
    )
}


@app.post("/chat")
def chat(request: ChatRequest):

    conversation = "\n".join(
        f"{message.role}: {message.content}"
        for message in request.messages
    )

    system_instruction = ROLE_INSTRUCTIONS.get(
        request.role,
        ROLE_INSTRUCTIONS["Python Tutor"]
    )

    try:
        answer = generate_response(conversation, system_instruction)

        if not answer:
            raise HTTPException(
                status_code=502,
                detail="Gemini returned an empty response."
            )

        return {"reply": answer}

    except HTTPException:
        raise

    except Exception as e:
        print(f"Gemini API error: {e}")

        error = str(e)

        if "504" in error or "DEADLINE_EXCEEDED" in error:
            raise HTTPException(
                status_code=504,
                detail="Gemini request timed out. Please try again later."
            )

        if "503" in error or "UNAVAILABLE" in error:
            raise HTTPException(
                status_code=503,
                detail="Gemini is temporarily unavailable."
            )

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the response."
        )
