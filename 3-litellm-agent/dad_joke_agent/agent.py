#import dependencies

import os # import python os module, to let your code interact with underlying OS
import random # py module for generating random numbers & suggestions

from google.adk.agents import Agent # imports the Agent class from google.adk framework.
from google.adk.models.lite_llm import LiteLlm

# LiteLLM Explanation:
# Lite LLM Model connector for ADK Agents to run non-gemini models.
# when running a non-gemini model, you can't use built-in gemini models tools

# declaration of the root agent
root_agent = Agent(
    # model='gemini-3.5-flash',
    model="gemini-robotics-er-2-preview",
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
