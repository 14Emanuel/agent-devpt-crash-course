# --- Import Dependencies...

# from google.adk.agents.llm_agent import Agent

from google.adk.agents import LlmAgent
from pydantic import BaseModel, Field # sort of data validation import

# baseModel: Defines the schema and handles parsing/serialization
# Field : Adds constraints, defaults, and schema metadata

#---- Define Output Schema ---


# This code defines a Pydantic data model named EmailContent: used mostly to structure and validate the email data
# Most comnonly for LLM structured outputs

class EmailContent(BaseModel):
    subject: str = Field(
        description = "The subject line of the email. Should be concise and description."
    )
    body: str = Field(
        description = "The main content of the email. Should be well-formatted with proper greeting, paragraphs, and signature."
    )

# --- Create Email Generator Agent ----
root_agent = LlmAgent(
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
    output_key = "email",
)
