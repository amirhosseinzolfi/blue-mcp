# resources.py
from mcp.server.fastmcp import FastMCP

# Example in-memory “knowledge base”
KB = {
    "version": "1.0.0",
    "motd": "Welcome to the remote MCP server. Explore tools/resources/prompts."
}

def register_resources(mcp: FastMCP) -> None:
    """
    Register read-only resources that agents can list/read to pull context.
    Keep resources non-mutating. Great for schemas, FAQs, policies, etc.
    """

    @mcp.resource("kb://info")
    def kb_info() -> str:
        """Server info & MOTD."""
        return f"version: {KB['version']}\nmotd: {KB['motd']}"

    # Example: expose a static Markdown page
    @mcp.resource("kb://onboarding")
    def onboarding_doc() -> str:
        return (
            "# Onboarding\n"
            "- Use `add`, `multiply`, `trim` tools\n"
            "- Read `kb://info` for MOTD\n"
            "- Use prompts via `prompts/list`\n"
        )
