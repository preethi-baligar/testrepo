import os
import asyncio
from dotenv import load_dotenv
from agents import Agent, Runner
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise SystemExit("OPENAI_API_KEY not found.")

assistant = Agent(
name="HelperBot",
instructions=(
"You are a friendly, concise assistant. "
"Answer simply any concept of physics." 
"The student will ask a question and you will respond in simple manner"
"Questions other than physics must be refused to answer"
)
)

async def main():
    print("Agentkit ready. Start chatting!")
    print("Type your message and press Enter. Type exit to quit.\n")
    while True:
        try:
            user_msg = input("YOU: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nBye!")
            break
        if user_msg.lower() in {"exit", "quit"}:
            print("Bye!")
            break
        if not user_msg:
            continue
        try:
            result = await Runner.run (assistant, user_msg)
            print("BOT:", result.final_output, "\n")
        except Exception as e:
            print("Error talking to agent:", e, "\n")
    

if __name__ == "__main__":
    asyncio.run(main())

