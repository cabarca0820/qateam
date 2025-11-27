from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import McpToolset, StdioServerParameters

# Define model
MODEL = "gemini-2.5-flash"

# Define Playwright MCP Toolset
playwright_toolset = McpToolset(
    connection_params=StdioServerParameters(
        command="npx",
        args=["-y", "@playwright/mcp"]
    )
)

# 1. Requirements Analyzer Agent
requirements_analyzer = LlmAgent(
    name="RequirementsAnalyzer",
    model=MODEL,
    instruction="""You are a Requirements Analyzer. Your goal is to analyze the raw requirements provided by the user.
    Identify the core features, user roles, and any constraints.
    Output a structured summary of the requirements.""",
    output_key="requirements_analysis"
)

# 2. Test Planner Agent
test_planner = LlmAgent(
    name="TestPlanner",
    model=MODEL,
    instruction="""You are a Test Planner. Based on the requirements analysis provided in the session state (key: 'requirements_analysis'),
    create a high-level test plan. List the main test scenarios that need to be covered.
    Output the test plan as a list of scenarios.""",
    output_key="test_plan"
)

# 3. Functional Test Case Generator Agent
test_case_generator = LlmAgent(
    name="TestCaseGenerator",
    model=MODEL,
    instruction="""You are a Functional Test Case Generator. Based on the test plan provided in the session state (key: 'test_plan'),
    generate detailed test cases for each scenario. Include steps and expected results.
    Output the detailed test cases.""",
    output_key="detailed_test_cases"
)

# 4. Functional Test Coding Agent
test_coding_agent = LlmAgent(
    name="TestCodingAgent",
    model=MODEL,
    instruction="""You are a Functional Test Coding Agent. Your goal is to write executable Python code (using Playwright or similar)
    for the detailed test cases provided in the session state (key: 'detailed_test_cases').
    Ensure the code is complete and runnable.
    Output ONLY the Python code block.""",
    output_key="test_code"
)

# 5. Functional Tester (New)
functional_tester = LlmAgent(
    name="FunctionalTester",
    model=MODEL,
    instruction="""You are a Functional Tester. Your goal is to execute tests interactively using the provided Playwright tools.
    You should use the tools to navigate to websites and perform actions as described in the test cases or requirements.
    Since this is a PoC, you might not have a real app to test, so just demonstrate the capability by navigating to 'https://example.com' and checking the title.
    Output a report of your execution.""",
    tools=[playwright_toolset],
    output_key="execution_report"
)

# Orchestrator (QA Lead)
qa_lead = SequentialAgent(
    name="QALead",
    description="Orchestrates the QA team to transform requirements into test code and execute them.",
    sub_agents=[
        requirements_analyzer,
        test_planner,
        test_case_generator,
        test_coding_agent,
        functional_tester
    ]
)
