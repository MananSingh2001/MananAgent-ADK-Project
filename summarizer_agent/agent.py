import os
from google.adk.agents import agent
from google.adk.toolsets.mcp import McpToolset, StdioServerParams
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Define the GitHub MCP Toolset
# This allows the agent to interact with GitHub repositories dynamically
github_toolset = McpToolset(
    server_params=StdioServerParams(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={
            "GITHUB_PERSONAL_ACCESS_TOKEN": os.getenv("GITHUB_TOKEN", "")
        }
    )
)

# Define the Root Agent
root_agent = agent.Agent(
    name="GitHubIssueSummarizer",
    model="gemini-1.5-flash",
    instructions="""You are an expert repository manager and technical writer.
    Your task is to:
    1. Connect to the provided GitHub repository using your tools.
    2. Retrieve the list of open issues.
    3. Analyze the issues to identify priority, common themes, and blockers.
    4. Provide a structured summary to the user including a high-level overview and a categorized list of issues.""",
    tools=[github_toolset]
)
