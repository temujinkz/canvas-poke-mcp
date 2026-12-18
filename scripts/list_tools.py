"""List the tools this MCP server exposes, as a quick smoke test.

Usage (with the server running and POKE_API_KEY set in your environment or .env):
    python scripts/list_tools.py http://localhost:8000/mcp
"""
import asyncio
import os
import re
import sys

from dotenv import load_dotenv
from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport


def short_hint(description: str) -> str:
    """First example question from a tool description, else its first sentence."""
    text = " ".join((description or "").split())
    questions = re.findall(r"'([^']+\?)'", text)
    if questions:
        return f'e.g. "{questions[0]}"'
    first = text.split(". ")[0]
    return first[:60].rstrip() + ("..." if len(first) > 60 else "")


async def main(url: str) -> None:
    key = os.environ["POKE_API_KEY"]
    async with Client(StreamableHttpTransport(url, headers={"x-api-key": key})) as client:
        tools = await client.list_tools()
        print(f"Connected to {url}: {len(tools)} tools\n")
        width = max(len(t.name) for t in tools)
        for tool in tools:
            print(f"  {tool.name.ljust(width)}  {short_hint(tool.description)}")


if __name__ == "__main__":
    load_dotenv()
    asyncio.run(main(sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8000/mcp"))
