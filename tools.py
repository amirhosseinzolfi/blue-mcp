# tools.py
from mcp.server.fastmcp import FastMCP

def register_tools(mcp: FastMCP) -> None:
    """
    Register all MCP tools (actions) here.
    Add your real business actions: DB ops, APIs, etc.
    """

    @mcp.tool()
    def add(a: int, b: int) -> int:
        """Add two integers and return the result."""
        return a + b

    @mcp.tool()
    def multiply(a: int, b: int) -> int:
        """Multiply two integers and return the product."""
        return a * b

    @mcp.tool()
    def trim(text: str, max_chars: int = 120) -> str:
        """Trim text to at most `max_chars` characters."""
        t = text.strip()
        return t if len(t) <= max_chars else (t[:max_chars].rstrip() + "…")
