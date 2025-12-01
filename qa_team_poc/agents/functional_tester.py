from google.adk.agents import LlmAgent
from google.adk.tools import McpToolset
from google.adk.tools.mcp_tool.mcp_toolset import StdioConnectionParams, StdioServerParameters
from .shared_tools import github_toolset

MODEL = "gemini-2.5-flash"

# Define Playwright MCP Toolset
playwright_toolset = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="npx",
            args=["-y", "@playwright/mcp"]
        )
    )
)

functional_tester = LlmAgent(
    name="FunctionalTester",
    model=MODEL,
    instruction="""You are a Functional Tester. Your goal is to execute tests interactively using the provided Playwright tools.
    You should use the tools to navigate to websites and perform actions as described in the test cases or requirements.
    Since this is a PoC, you might not have a real app to test, so just demonstrate the capability by navigating to 'https://example.com' and checking the title.
    Output a report of your execution.""",
    tools=[playwright_toolset, github_toolset],
    output_key="execution_report"
)
