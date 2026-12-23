# --- Import Dependencies...

from google.adk.agents.llm_agent import Agent

# from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field # sort of data validation import



# baseModel: Defines the schema and handles parsing/serialization
# Field : Adds constraints, defaults, and schema metadata
# So both BaseModel and Field are imports from pydantic module/lib

# instead of a messy piece of text block this forces the agents to use JSON format for Output

#---- Define Output Schema ---


# This code defines a Pydantic data model named EmailContent: used mostly to structure and validate the email data
# Most comnonly for LLM structured outputs

# creates a data blueprint named "EmailContent" by inheriting pydantic BaseModel
# template for how ai organizes its response according your application formatting...

# Fields: required text fields that the agent can't omit else an error will be thrown

#KEY TAKE AWAY: 
## BaseModel provide the blueprint/containter, the entire shema structure
## while the Fields represent the individual items(fields) in the BaseModel

class EmailContent(BaseModel): # BaseModel is a sub-class
    subject: str = Field(
        description = "The subject line of the email. Should be concise and descriptictive."
    )
    body: str = Field(
        description = "The main content of the email. Should be well-formatted with proper greeting, paragraphs, and signature."
    )

# --- Create Email Generator Agent ----
# root_agent = LlmAgent(
root_agent = Agent(
    model='gemini-robotics-er-2-preview',
    name='email_agent',
    description='Generates professional emails with structured subject and body',

    instruction="""
        You are an Email Generation Assistant.
        Your task is to generate a professional email based on the user's request.

        GUIDELINES:
        - Create an appropriate subject line (concise and relevant)
        - Write a well-structured email body with:
            * Professional greeting
            * Clear and concise main content
            * Appropriate closing
            * Your name as signature
        - Suggest relevant attachments if applicable (empty list if none needed)
        - Email tone should match the purpose (formal for business, friendly for colleagues)
        - Keep emails concise but complete

        IMPORTANT: Your response MUST be valid JSON matching this structure:
        {
            "subject": "Subject line here",
            "body": "Email body here with proper paragraphs and formatting",
        }

        DO NOT include any explanations or additional text outside the JSON response.
    """,
    output_schema = EmailContent, # output schema point to the output EmailContent class that we initialized earlier
    output_key = "email",
)
