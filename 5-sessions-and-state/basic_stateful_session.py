"""basic_stateful_session.py file: it's a script that demonstrates how to create, run and ...
inspect a stateful session using Google ADK """ 

# main function : to give question_answering_agent access to pre-existing user context(state) 
                # so it can answer questions personlized to the user
 
### 1. import Dependencies...
import uuid
# uuid - universal unique identifier
## built-in standard library module for generating and parsing RFC 9562 UUIDs
## role: it creates a unique SESSION_ID so that each conversation session is distinct and doesn't collide with another user/session runs


from dotenv import load_dotenv 
## reads key-value pairs from local .env file and loads them into your environment variable (os.environ)
## calling load_dotenv() securely loads sensitive configuration values e.g your Google Gemini API KEY - without hardcoding them directly into the python script

from google.adk.runners import Runner 
# this is the code orchestration(execution) engine that runs the ADK agents
## role: it connects our agent (question_answering_agent), our application name and our session service together
## when you call runner.run(...), it handles sending the user message to the model, fetching the session state, and yielding response events

from google.adk.sessions import InMemorySessionService
# this is in-memory session storage service provided by google ADK
## it stores conversation sessions, events, and state dictionaries directly in your computer's RAM(Not a persisten Storage)
'''role: session management: it handles creating, retrieving (get_session), and tracking stateful session data like
'initial_state' during the scripts's run-once the script exits, this memory is cleared
'''
from google.genai import types
from question_answering_agent import question_answering_agent

load_dotenv()

# Create a new session service to store state (initializes session storage)
session_service_stateful = InMemorySessionService()


initial_state = {
    "user_name":"Brandon Hancock",
    "user_preferences": """
        I like to play Pickleball Disc Golf, and Tennis.
        My favorite food is Mexican.
        My favorite TV show is Game of Thrones.
        Loves it when people like and subscribe to his YouTube channel.
    """,
}


# Create a NEW session
APP_NAME = "Brandon Bot"
USER_ID = "brandon_hancock"
SESSION_ID = str(uuid.uuid4())
stateful_session = session_service_stateful.create_session(
    app_name=APP_NAME,
    user_id=USER_ID
    session_id=SESSION_ID,
    state=initial_state,
)
print("CREATED NEW SESSION:")
print(f"\tSession ID: {SESSION_ID}")

runner = Runner(
    agent=question_answering_agent,
    app_name=APP_NAME,
    session_service=session_service_stateful,
)

new_message = types.Context(
    role="user", parts=[types.Part(What is Brandon's favorite TV show?)]
)

for event in runner.run(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=new_message,    
):

    if events.is_final_response():
        if event.content and event.content.parts:
            print(f"Final Response: {event.content.parts[0].text}")


print("==== Session Event Exploration ====")
session = session_service_stateful.get_session(
    app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID
)

# Log final Session state
print("=== Final Session State ===")
for key, value in session.state.items():
    print(f"{key}:{value}")