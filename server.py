# mcp_server.py to connect the mcp to fast API
from fastmcp import FastMCP
from main import app  # Import your FastAPI app

# Convert FastAPI app to MCP server
mcp = FastMCP.from_fastapi(
    app=app,
    name="Expense Tracker server",
)


if __name__ == "__main__":
    mcp.run()
