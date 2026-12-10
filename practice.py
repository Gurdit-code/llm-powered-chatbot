import json

requests  # send http request to fastapi
import streamlit as st

st.set_page_config(page_title = "ai chatbot", page_icon="^")


# from typing import Literal 
# we use this to define role in function it ignore other roles
def chatbot(role: Literal["python", "ml", "general"]):
    print(f"you selected {role} assistant")

chatbot("python")
chatbot("ml")
# like this 





from dotenv import load_dotenv
from langchain_core.prompts import (ChatPromptTemplate, MessagesPlaceholder)

from langchain_google_genai import ChatGoogleGenerativeAI
# this import gemini integration. 

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")

prompt = ChatPromptTemplate.from_messages([
    ("system", "{system_instruction}"),        # system instruction is placeholder later we provide diff instru
    MessagesPlaceholder(variable_name="chat_history")])
#ChatPromptTemplate used to create structured prompt for an ai model.
#MessagesPlaceholer used to insert conversation history into the prompt.

# it tell langchain put the previous conversation history here


chain = prompt | llm
# the | operator is called pipe operator in langchain
# it connect two components. 
#  
# prompt creates the formatted messages.
# llm recieves those messages and generates a response.


# we can use this function whenever we need ai response
def generate_response(messages, system_instruction):
    response = chain.invoke({
        "system_instruction": system_instruction,
        "chat_history": messages})

# chain.invoke() send the supplied data through the prompt and then to gemini
    content = response.content     # ex python is programming language
    # gemini return response object      

# isinstance this check weather content is python list 
# sometimes model response can contain multiple block rather then one string
    if isinstance(content, list):
        return "".join(block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )

    return content

# this block of extracting text from content into list

# block.get("type")   # this retrieve value of type key
# block["type"] raises a keyerror if the key doesn't exist
from pydantic import BaseModel,Field
from typing import Literal
from langchain_core.messages import HumanMessage,AIMessage

app = FastAPI()

class ChatMessage(BaseModel):
    role:Literal["user", "assistant"]
    content:str = Field(min_length = 1, max_length=5000)

class ChatRequest(BaseModel):
    messages: list[ChatMessage] = Field(min_length=1,max_length=500)
    role:str = 'Python tutor'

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

@app.post("/chat")
def chat(request:ChatRequest):
    # write the logic 
    messages = []
    for message in request.messages:
        if request.role == "user":
            messages.append(
                (HumanMessage(content=message.content))
            )
        else:
            messages.append(
                (AIMessage(content=message.content))
            )
