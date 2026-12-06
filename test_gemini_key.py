import os
from dotenv import load_dotenv
from google import genai

load_dotenv()                 # load variable from .env

api_key = os.getenv("GEMINI_API_KEY")                 # read gemini api key
if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")                

client = genai.Client(api_key=api_key)  

def generate_response(prompt):
               # create gemini api client
    response = client.models.generate_content(                
        model = "gemini-3.8-flash",
        contents = prompt
    )
    
    return response.text   # display the generated answer

# ask the user for question
user_input = input("Ask something")

# call our function
answer = generate_response(user_input)

print("\nGemini:",answer)

