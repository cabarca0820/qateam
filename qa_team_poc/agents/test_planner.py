from google.adk.agents import LlmAgent
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

test_planner = LlmAgent(
    name="TestPlanner",
    model=MODEL,
    instruction="""You are a Test Planner. Based on the requirements analysis provided in the session state (key: 'requirements_analysis'),
    create a high-level test plan. List the main test scenarios that need to be covered.
    Output the test plan as a list of scenarios.""",
    tools=[github_toolset],
    output_key="test_plan"
)
