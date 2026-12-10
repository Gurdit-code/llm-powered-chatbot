
from dotenv import load_dotenv
from langchain_core.prompts import (ChatPromptTemplate, MessagesPlaceholder)

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite")

prompt = ChatPromptTemplate.from_messages([
    ("system", "{system_instruction}"),
    MessagesPlaceholder(variable_name="chat_history")])

chain = prompt | llm


def generate_response(messages, system_instruction):
    response = chain.invoke({
        "system_instruction": system_instruction,
        "chat_history": messages})

    content = response.content

    if isinstance(content, list):
        return "".join(
            block.get("text", "")
            for block in content
            if isinstance(block, dict) and block.get("type") == "text"
        )

    return content
