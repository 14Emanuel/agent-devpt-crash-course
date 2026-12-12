#import depencies...

from datetime import datetime   # import datetime class from the date/time module/lib
from google.adk.agents import Agent  # import agent class 'agent' - checkout docs

# google.adk.tools is the module/library for tools that can be used by an agent

from google.adk.tools import get_user_choice # import get_user_choice tool - checkout docs
from google.adk.tools.google_maps_grounding_tool import google_maps_grounding # import google maps grounding tool - checkout docs

# from google.adk.tools import google_search # import google search tool - checkout docs
# from google.adk.code_executors import BuiltInCodeExecutor # import built-in code executor - checkout docs

# custom function tool that can be called by an agent
# task play around with custom tool and write as much till i am confident of the understanding

def get_current_time() -> dict:
    """
    Get the current time in the format YYYY-MM-DD HH:MM:SS
    """
    return {
        "current_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }

root_agent = Agent(
    name="tool_agent",
    model="gemini-robotics-er-2-preview",
    description="Tool agent",
    instruction="""
    You are a helpful assistant that can use the following tools:
    - get_user_choice
    - google_maps_grounding
    """,
    tools=[get_user_choice, google_maps_grounding],
    # tools=[google_search],
    # code_executor=BuiltInCodeExecutor(),
    # tools=[get_current_time],
    # tools=[google_search, get_current_time], # <--- Doesn't work
)
