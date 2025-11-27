from google.adk.agents import Agent
from google.adk.tools import google_search

MODEL = "gemini-2.5-flash"

search_agent = Agent(
    name="SearchAgent",
    model=MODEL,
    description="A helpful assistant that can search the web using Google Search.",
    instruction="You are a search assistant. Use the google_search tool to find information requested by the user.",
    tools=[google_search]
)
