from dotenv import load_dotenv
import os
import asyncio
from agents import Agent, Runner

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    print("API key not found. Please check your env file.")
    exit()
else:
    print("API key loaded successfully!")

my_agent = Agent(
    name="HelperBot",
    instructions="You are a friendly assistant. Answer simply and clearly."
)

async def main():
    user_message = "What is the capital of France?"
    result = await Runner.run(my_agent, user_message)
    print("USER:", user_message)
    print("AGENT:", result.final_output)

if __name__ == "__main__":
    asyncio.run(main()) 