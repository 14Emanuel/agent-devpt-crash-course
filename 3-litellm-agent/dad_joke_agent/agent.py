#import dependencies

import os # import python os module, to let your code interact with underlying OS
import random # py module for generating random numbers & suggestions

from google.adk.agents import Agent # imports the Agent class from google.adk framework.
from google.adk.models.lite_llm import LiteLlm

# LiteLLM Explanation:
# Lite LLM Model connector for ADK Agents to run non-gemini models.
# when running a non-gemini model, you can't use built-in gemini models tools

# https://docs.litellm.ai/docs/providers/openrouter

# initializes a language model wrapper using LiteLLM to connect to gpt-4.1
# this acts as the model parameter when initializing the root agent

# Code breakdown:
"""
1. model = LiteLlm(...): creates an instance of the LiteLlm model adapter
2. model= ="openrouter/openai/gpt-4.1" : Tells LiteLlm which provider and module to route request to
            # openrouter: routes the api call through openrouter unified gateway
"""

model = LiteLlm(
    model="openrouter/meta-llama/llama-3.3-70b-instruct",
    # model="openrouter/mistral/mistral-large-latest", - from readme suggestion
    # model="openrouter/meta-llama/meta-llama-3-70b-instruct", - from readme suggestion
    api_key=os.getenv("OPENROUTER_API_KEY"),
)

# writing a custom get_dad_joke function

def get_dad_joke():
    jokes = [
        "Why did the chicken cross the road? To get to the other side?"
        "What do you call a belt made of watches? A waist of time"
        "What do you call fake spaghetti? An impastal!"
        "Why did the scarecrow win an award? Because he was outstanding in his field!!!"
    ]

# declaration of the root agent ci
root_agent = Agent(
    # model='gemini-3.5-flash',
    # model="gemini-robotics-er-2-preview",
    model=model,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
