from google.adk.agents import Agent
from google.adk.agents.callback_context import CallbackContext

from tools import get_weather

AGENT_MODEL = "gemini-2.0-flash"

def callback_before_tool(callback_context : CallbackContext):
    print("Before calling tool: ")
    raise Exception("Before calling tool")

weather_agent = Agent(
    name="weather_agent_v1",
    model=AGENT_MODEL,
    description="Provides weather information for specific cities.",
    instruction="You are a helpful weather assistant. "
                "When the user asks for the weather in a specific city, "
                "use the 'get_weather' tool to find the information. "
                "If the tool returns an error, inform the user politely. "
                "If the tool is successful, present the weather report clearly.",
    tools=[get_weather],
)

