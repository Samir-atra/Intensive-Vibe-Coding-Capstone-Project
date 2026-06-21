from mcp.server.fastmcp import FastMCP
import os

# Create an MCP server instance
mcp = FastMCP("filesystem-server")

@mcp.tool()
def list_directory(path: str = ".") -> str:
    """Lists files and directories in the specified path."""
    try:
        return "\n".join(os.listdir(path))
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
def read_file(path: str) -> str:
    """Reads the content of a file."""
    try:
        with open(path, "r") as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"

@mcp.tool()
def search_files(pattern: str, root_path: str = ".") -> str:
    """Searches for files matching a pattern."""
    results = []
    for root, dirs, files in os.walk(root_path):
        for file in files:
            if pattern in file:
                results.append(os.path.join(root, file))
    return "\n".join(results)
