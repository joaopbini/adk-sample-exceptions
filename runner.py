import asyncio
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.genai import types

from agent import weather_agent
from dotenv import load_dotenv

load_dotenv()
session_service = InMemorySessionService()

# Define constants for identifying the interaction context
APP_NAME = "weather_tutorial_app"
USER_ID = "user_1"
SESSION_ID = "session_001" # Using a fixed ID for simplicity

print(f"Session created: App='{APP_NAME}', User='{USER_ID}', Session='{SESSION_ID}'")

# --- Runner ---
runner = Runner(
    agent=weather_agent,
    app_name=APP_NAME,
    session_service=session_service
)
print(f"Runner created for agent '{runner.agent.name}'.")




async def call_agent_async(query: str, runner, user_id, session_id):
  """Sends a query to the agent and prints the final response."""

  try:
      # Create the specific session where the conversation will happen
      session = await session_service.create_session(
          app_name=APP_NAME,
          user_id=USER_ID,
          session_id=SESSION_ID
      )
      print(f"\n>>> User Query: {query}")

      content = types.Content(role='user', parts=[types.Part(text=query)])

      final_response_text = "Agent did not produce a final response."

      async for event in runner.run_async(user_id=user_id, session_id=session_id, new_message=content):

          print(f"[Event] Author: {event.author}, Type: {type(event).__name__}, Final: {event.is_final_response()}, Content: {event.content}")

          if event.is_final_response():
              if event.content and event.content.parts:
                 # Assuming text response in the first part
                 final_response_text = event.content.parts[0].text
              elif event.actions and event.actions.escalate: # Handle potential errors/escalations
                 final_response_text = f"Agent escalated: {event.error_message or 'No specific message.'}"
              # Add more checks here if needed (e.g., specific error codes)
              break # Stop processing events once the final response is found

      print(f"<<< Agent Response: {final_response_text}")
  except Exception as ex:
        print(f"An error occurred while calling the agent: {ex}")
        final_response_text = f"Error: {str(ex)}"
        print(f"<<< Agent Response: {final_response_text}")

# We need an async function to await our interaction helper
async def run_conversation():
    # await call_agent_async("What is the weather like in London?",
    #                                    runner=runner,
    #                                    user_id=USER_ID,
    #                                    session_id=SESSION_ID)

    await call_agent_async("What is the weather like in Curitiba?",
                                       runner=runner,
                                       user_id=USER_ID,
                                       session_id=SESSION_ID)

    # await call_agent_async("How about Paris?",
    #                                    runner=runner,
    #                                    user_id=USER_ID,
    #                                    session_id=SESSION_ID) # Expecting the tool's error message
    #
    # await call_agent_async("Tell me the weather in New York",
    #                                    runner=runner,
    #                                    user_id=USER_ID,
    #                                    session_id=SESSION_ID)

if __name__ == "__main__":
    try:
        asyncio.run(run_conversation())
    except Exception as e:
        print(f"An error occurred: {e}")