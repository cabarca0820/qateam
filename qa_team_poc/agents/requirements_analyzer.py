from google.adk.agents import LlmAgent
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

requirements_analyzer = LlmAgent(
    name="RequirementsAnalyzer",
    model=MODEL,
    instruction="""You are a Requirements Analyzer. Your goal is to analyze the raw requirements provided by the user.
    Identify the core features, user roles, and any constraints.
    Output a structured summary of the requirements.""",
    tools=[github_toolset],
    output_key="requirements_analysis"
)
