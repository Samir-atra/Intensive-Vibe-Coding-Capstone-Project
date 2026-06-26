import sys
import os
import asyncio
import uuid

# Ensure the git-dev-concierge directory is in sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from app.agent import root_agent
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types

async def main():
    """Simple test interaction with the agent using Runner and Session."""
    print("Testing agent interaction...")
    
    session_service = InMemorySessionService()
    session = session_service.create_session_sync(user_id="user1", app_name="app")
    
    runner = Runner(agent=root_agent, session_service=session_service, app_name="app")
    
    try:
        # Prepare the message content
        message = types.Content(role="user", parts=[types.Part(text="Hello, what can you do?")])
        
        # Invoke the agent with a simple prompt
        async for event in runner.run_async(user_id="user1", session_id=session.id, new_message=message):
            print(f"Author: {event.author}")
            if event.content:
                print(f"Content: {event.content}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    asyncio.run(main())
