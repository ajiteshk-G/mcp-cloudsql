from google.adk.agents import Agent
from toolbox_core import ToolboxSyncClient

toolbox = ToolboxSyncClient("https://toolbox-1047195478355.us-central1.run.app")

# Load single tool
# tools = toolbox.load_tool('search-hotels-by-location')

# Load all the tools
tools = toolbox.load_toolset('my_first_toolset')

root_agent = Agent(
    name="loan_agent",
    model="gemini-2.5-flash",
    description=(
        "Agent to answer questions about Loan Applications from a specific city"
    ),
    instruction=(
        "You are a helpful agent who can answer user questions about the applications pending for Underwriter. If asked about applications from a specific city, use the get-applications-by-location tool with the city name."
   ),
    tools=tools,
)