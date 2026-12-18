from openai import OpenAI
from dotenv import load_dotenv
import os
# Load variables from .env
load_dotenv()
#Get your API key from the environment

api_key = os.getenv("ΟΡΕΝΑΙ_ΑΡΙ_KEY")
if not api_key:
    print("API key not found!") 
else:
    print("API key loaded successfully!")
# Sending a small test message to OpenAI
try:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[{"role": "user", "content": "Say Hello, OpenAI"}]
    )
    print("OpenAI replied:", response.choices[0].message.content)
except Exception as e:
    print("Something went wrong:", e)