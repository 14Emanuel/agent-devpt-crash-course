from datetime import datetime

from google.adk.agents import Agent
from google.adk.tools import get_user_choice, google_search
from google.adk.tools.agent_tool import AgentTool
from google.adk.code_executors import BuiltInCodeExecutor


def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS.
    """
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }


search_agent = Agent(
    name="search_agent",
    model="gemini-robotics-er-2-preview",
    description="Searches the web for up-to-date information using Google Search.",
    instruction="""
    You are a web search specialist.
    Use the google_search tool to find accurate, up-to-date information for the user's request
    and return a clear, concise summary of what you found.
    """,
    tools=[google_search],
)


code_execution_agent = Agent(
    name="code_execution_agent",
    model="gemini-robotics-er-2-preview",
    description="Executes Python code to perform calculations, data processing, and verification.",
    instruction="""
    You are a Python code execution specialist.
    Write and execute Python code using your built-in code executor to solve calculations,
    process data, or verify logic, and return the computed result clearly.
    """,
    code_executor=BuiltInCodeExecutor(),
)


root_agent = Agent(
    name="tool_agent",
    model="gemini-robotics-er-2-preview",
    description="Coordinator agent that combines AgentTools with custom function tools.",
    instruction="""
    You are a helpful assistant with access to the following tools:
    - search_agent: Use this to look up current or web-based information.
    - code_execution_agent: Use this to write and run Python code for calculations or data processing.
    - get_current_time: Use this to check the current date and time.

    Delegate web lookups to search_agent and Python computation to code_execution_agent,
    and combine their results with your other tools as needed.
    """,
    tools=[
        AgentTool(search_agent),
        AgentTool(code_execution_agent),
        get_current_time,
    ],
)
