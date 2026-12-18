import sys
import os   
from dotenv import load_dotenv
from agents import Agent, Runner
load_dotenv()


draft_agent = Agent(

name="Draft Agent",
instructions=(
""" You are a precise problem solver.
Given a task, provide a short logical answer with reasoning.
End with 'Answer: <your result>."""
)
)

reflect_agent = Agent(
name="Reflect Agent",
instructions=(
""" Review the given answer carefully.
If there are factual or calculation errors, identify them clearly.
If the answer is correct, say 'No issues found'.
Then give one short improvement suggestion if possible."""
)
)

revise_agent = Agent(
name="Revise Agent",
instructions=(
"""Revise the original answer based on the feedback.
Fix any detected issues. Keep the reasoning short.
Return only two lines: \n
1. A short summary of what was fixed.\n
2. Final Answer: <your result>"."""
)
)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a task to solve.")
        print("Example: python reflect_revise_agent.py \"Find the sum of first 5 even numbers.\"")
        sys.exit(1)
        task = "".join(sys.argv[1:])
        
print("\nRunning Reflect & Revise on task: (task}\n")


def reflect_and_revise(task: str) -> str:
    """Run the 3-step reflect and revise workflow for a single task."""
    draft_result = Runner.run_sync(draft_agent, task)
    draft_output = draft_result.final_output

    reflection_result = Runner.run_sync(reflect_agent, draft_output)
    feedback = reflection_result.final_output

    combined_input = f"Original Answer:\n {draft_output}\n\nFeedback: \n{feedback}"
    revision_result = Runner.run_sync(revise_agent, combined_input)