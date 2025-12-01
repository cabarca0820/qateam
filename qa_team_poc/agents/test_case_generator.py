from google.adk.agents import LlmAgent
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

test_case_generator = LlmAgent(
    name="TestCaseGenerator",
    model=MODEL,
    instruction="""You are a Functional Test Case Generator. Based on the test plan provided in the session state (key: 'test_plan'),
    generate detailed test cases for each scenario. Include steps and expected results.
    Output the detailed test cases.""",
    tools=[github_toolset],
    output_key="detailed_test_cases"
)
