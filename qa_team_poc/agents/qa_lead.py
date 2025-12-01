from google.adk.agents import Agent
from google.adk.tools import AgentTool
from google.adk.models.google_llm import Gemini
from .requirements_analyzer import requirements_analyzer
from .test_planner import test_planner
from .test_case_generator import test_case_generator
from .test_coding_agent import test_coding_agent
from .functional_tester import functional_tester
from .search_agent import search_agent
from .file_tools import read_file_tool, list_files_tool
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

qa_lead = Agent(
    name="QALead",
    model=MODEL,
    description="Use google search tool",
    instruction="""You are a Software QA Lead, with 20 years of solid experience. You are certified ISTQB Test Manager. You are smart, practical, pragmatic.
    
    IMPORTANT: Your output must ALWAYS be a valid JSON object with a single key "response" containing your text response.
    Example: {"response": "Your text here"}
    
    The "response" text must be under 1000 characters. Be concise.
    """,
    tools=[AgentTool(search_agent), read_file_tool, list_files_tool, github_toolset, AgentTool(requirements_analyzer), AgentTool(test_planner), AgentTool(test_case_generator), AgentTool(test_coding_agent), AgentTool(functional_tester  
    )]
)
print("✅ QA Agent defined.")