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
2. model = "openrouter/openai/gpt-4.1" : Tells LiteLlm which provider and module to route request to
            # openrouter: routes the api call through openrouter unified gateway
"""

# LiteLlm is great on God... access to 100+ models via a single api key call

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

        # these seems like sample dad jokes exmples to guide the generating agent...
    ]
    return random.choice(jokes)

# declaration of the root agent ci
root_agent = Agent(
    # so agent properties orders doesn't like really matter so much
    model=model,
    name='get_dad_joke',
    description='Dad joke agent.',
    instruction="""
    You are a helpful assistant that can tell dad jokes. 
    Only use the tool `get_dad_joke` to tell jokes.
    """,
    # tools=[get_dad_joke], # here the tool is the custom dad joke function we declared above..
)
