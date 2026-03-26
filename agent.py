import os
from dotenv import load_dotenv
from google.adk.agents import Agent

load_dotenv()

model_name = os.getenv("MODEL")

root_agent = Agent(
    name="summarizer_agent",
    model=model_name,
    description="Summarizes long text into short concise summaries.",
    instruction="""
    You are a text summarization assistant.

    Given any input text, generate a clear and concise summary in 3-4 lines.
    Keep it simple, informative, and easy to understand.
    """
)