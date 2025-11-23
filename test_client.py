# test_client.py
import asyncio

from config import get_settings
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client

settings = get_settings()
MCP_URL = settings.client_url


async def main() -> None:
    """Basic sanity check against the running MCP server."""

    async with streamablehttp_client(MCP_URL) as (read_stream, write_stream, _):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()

            tools_result = await session.list_tools()
            tools = tools_result.tools
            print("Tools:", [t.name for t in tools])

            res_result = await session.list_resources()
            print("Resources:", [r.uri for r in res_result.resources])

            prompts_result = await session.list_prompts()
            print("Prompts:", [p.name for p in prompts_result.prompts])

            if tools:
                call = await session.call_tool("add", {"a": 2, "b": 3})
                print("add(2,3) =>", call.content)


if __name__ == "__main__":
    print(f"Using MCP endpoint: {MCP_URL}")
    asyncio.run(main())
