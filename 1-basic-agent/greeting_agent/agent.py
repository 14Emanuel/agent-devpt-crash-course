#import agent class from google adk
# this is the central brain giving the agent blueprint.. top priority import
from google.adk.agents import Agent 

# from: specifies exact package path from which you want to retrieve a resource
# google.adk is the package
# adk : the agent development kit from google housing agent architecture, server and runtime resource
# agents is the module
# import Agent from agents class
# Agent is the class being imported from the agents module

# root agent - this is the entry point to all the request yu gonna be 
# sending out to other agents

#i have learnt a lot since starting this codelab i can't even imagine how far 
#it has brought me in my journey of becoming an AI engineer today am 
#a fullblown AI engineer 

root_agent = Agent(
    name="greeting_agent",
    # https://ai.google.dev/gemini-api/docs/models
    model="gemini-3.5-flash-lite",
    # model="gemini-2.5-flash-native-audio-preview-12-2025", - this can be used to test live audio interaction
    description="Greeting agent",
    instruction="""
    You are a helpful assistant that greets the user. 
    Ask for the user's name and greet them by name.

    Ask them their country and tell them the capital city

    """,
)
