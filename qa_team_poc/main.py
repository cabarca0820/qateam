import asyncio
import logging
from google.adk.runners import Runner
from google.adk.sessions import InMemorySessionService
from google.genai import types
from agents.qa_lead import qa_lead

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

APP_NAME = "qa_team_poc"
USER_ID = "user_1"
SESSION_ID = "session_1"

retry_config=types.HttpRetryOptions(
    attempts=5,  # Maximum retry attempts
    exp_base=7,  # Delay multiplier
    initial_delay=1, # Initial delay before first retry (in seconds)
    http_status_codes=[429, 500, 503, 504] # Retry on these HTTP errors
)

async def main():
    # Get user input
    print("Welcome to the AI QA Team!")
    import os
    user_query = input("Is there something you want to ask with the QA Team? (Or enter a file path to a PRD): ")
    
    if os.path.isfile(user_query):
        try:
            with open(user_query, 'r') as f:
                user_query = f.read()
            print(f"Loaded content from {user_query[:20]}...")
        except Exception as e:
            print(f"Error reading file: {e}")
    
    # Setup session
    session_service = InMemorySessionService()
    await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID)
    
    runner = Runner(
        agent=qa_lead,
        app_name=APP_NAME,
        session_service=session_service
    )

    # TODO: Limit the number of characters in the user query

    import json
    
    events = await runner.run_debug(user_query)
    
    final_text = ""
    print("\n--- Agent Execution ---")
    for event in events:
        # print(f"DEBUG: Event: {event}") # Uncomment for full debug
        if hasattr(event, 'author') and event.author == "QALead" and event.content:
            for part in event.content.parts:
                if part.text:
                    # Print the text as it arrives (thinking/response)
                    print(part.text, end="", flush=True)
                    final_text += part.text
    print("\n-----------------------\n")
    
    # Try to parse the final text as JSON to extract the "response" field
    try:
        # Find the last JSON object in the text (in case of multiple outputs or thoughts mixed in)
        # This is a simple heuristic; might need robust parsing if thoughts are interleaved
        start_index = final_text.rfind('{')
        end_index = final_text.rfind('}')
        if start_index != -1 and end_index != -1 and start_index < end_index:
            json_str = final_text[start_index:end_index+1]
            print(f"\nFinal JSON Output:\n{json_str}")
        else:
            print(f"\nCould not find JSON in output. Raw text:\n{final_text}")
    except Exception as e:
        print(f"\nError parsing output: {e}")
    finally:
        # Explicitly close the toolsets to prevent asyncio/anyio errors
        print("Cleaning up toolsets...")
        from agents.functional_tester import playwright_toolset
        from agents.shared_tools import github_toolset
        
        if hasattr(playwright_toolset, 'close'):
            await playwright_toolset.close()
        if hasattr(github_toolset, 'close'):
            await github_toolset.close()
        print("Cleanup complete.")

if __name__ == "__main__":
    asyncio.run(main())
