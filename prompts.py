# prompts.py
from mcp.server.fastmcp import FastMCP

def register_prompts(mcp: FastMCP) -> None:
    """
    Register reusable prompt templates.
    Clients can fetch and use these to steer their LLM interactions.
    """

    @mcp.prompt("polite_reply")
    def polite_reply(context: str):
        """
        Be brief, polite, and helpful.
        """
        return {
            "description": "Brief, polite answer to the user's context.",
            "messages": [
                {"role": "system", "content": "You are helpful and concise."},
                {"role": "user", "content": f"{context}"},
            ],
        }

    @mcp.prompt("concise_summary")
    def concise_summary(topic: str):
        """
        Ask the model to summarize a topic in 3 bullet points.
        """
        return {
            "description": "Summarize a topic in exactly 3 bullets.",
            "messages": [
                {"role": "system", "content": "Write exactly 3 concise bullets."},
                {"role": "user", "content": f"Summarize: {topic}"},
            ],
        }
