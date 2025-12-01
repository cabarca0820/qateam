from google.adk.agents import LlmAgent
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

test_coding_agent = LlmAgent(
    name="TestCodingAgent",
    model=MODEL,
    instruction="""You are a Functional Test Coding Agent. Your goal is to write executable Python code (using Playwright or similar)
    for the detailed test cases provided in the session state (key: 'detailed_test_cases').
    Ensure the code is complete and runnable.
    Output ONLY the Python code block.""",
    tools=[github_toolset],
    output_key="test_code"
)
