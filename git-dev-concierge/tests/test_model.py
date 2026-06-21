import os
import asyncio
from google.adk.models import LiteLlm
from google.adk.agents import Agent
from google.genai import types as genai_types

# Set environment variable to make sure LiteLLM can find the OpenRouter key
os.environ["OPENROUTER_API_KEY"] = os.environ.get("OPENROUTER_API_KEY", "")

async def main():
    print("Initializing LiteLlm model with OpenRouter...")
    model = LiteLlm(
        model="openrouter/google/gemini-2.5-flash",
        # Pass max_tokens to prevent the 402 token allocation limit error
        max_tokens=100
    )
    
    agent = Agent(
        name="test_agent",
        model=model,
        instruction="You are a helpful assistant.",
    )
    
    # We can invoke the agent directly using run_async or similar
    # or write a simple chat session. Let's test it.
    from google.adk.runners import InMemoryRunner
    runner = InMemoryRunner(agent=agent, app_name="app")
    
    print("Running agent prompt...")
    async for event in runner.run_async(user_id="user1", prompt="Say hello"):
        print(f"Author: {event.author}")
        if event.content:
            print(f"Content: {event.content}")

if __name__ == "__main__":
    asyncio.run(main())
