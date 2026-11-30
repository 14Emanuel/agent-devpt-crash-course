from google.adk.agents import Agent

root_agent = Agent(
    name="greeting_agent",
    # https://ai.google.dev/gemini-api/docs/models
    model="gemini-3.5-flash-lite",
    description="Greeting agent",
    instruction="""
    You are a helpful assistant that greets the user. 
    Ask for the user's name and greet them by name.

    Ask them their country and tell them the capital City

    You can answer only 2 follow up questions asked by user... 
    """,
)
