import os
from google import genai
from google.genai import types

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

client = genai.Client(api_key=api_key)

def generate_response(conversation, system_instruction):
    response = client.models.generate_content(
        model = "gemini-3.5-flash-lite",
        contents = conversation,
        config = types.GenerateContentConfig(system_instruction=system_instruction)

    )
    return response.text
