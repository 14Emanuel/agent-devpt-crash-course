from datetime import datetime

from google.adk.agents import Agent
from google.adk.tools import get_user_choice, google_search
from google.adk.tools.agent_tool import AgentTool


def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS.
    """
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


search_agent = Agent(
    name="search_agent",
    model="gemini-2.0-flash",
    description="Searches the web for up-to-date information using Google Search.",
    instruction="""
    You are a web search specialist.
    Use the google_search tool to find accurate, up-to-date information for the user's request
    and return a clear, concise summary of what you found.
    """,
    tools=[google_search],
)


root_agent = Agent(
    name="tool_agent",
    model="gemini-2.0-flash",
    description="Coordinator agent that combines AgentTool with custom and interactive function tools.",
    instruction="""
    You are a helpful assistant with access to the following tools:
    - search_agent: Use this to look up current or web-based information.
    - get_current_time: Use this to check the current date and time.
    - get_user_choice: Use this when you want the user to pick from specific options.

    Use search_agent whenever you need live web information, and combine its results
    with your other tools as needed.
    """,
    tools=[
        AgentTool(search_agent),
        get_current_time,
        get_user_choice,
    ],
)
