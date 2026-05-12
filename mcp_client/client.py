"""MCP Client — loads MCP servers and provides tool registry for LangGraph."""

import asyncio
import os

from langchain_mcp_adapters.client import MultiServerMCPClient

from mcp_servers.calendar_server import server as calendar_server
from mcp_servers.weather_server import server as weather_server
from mcp_servers.memory_server import server as memory_server


async def _get_mcp_client_async():
    """Create MCP client connected to local servers via in-process transport."""
    client = MultiServerMCPClient(
        connections={
            "calendar": calendar_server,
            "weather": weather_server,
            "memory": memory_server,
        }
    )
    return client


def get_mcp_tools():
    """Get all MCP tools as LangChain tools."""
    return asyncio.run(_get_mcp_tools_async())


async def _get_mcp_tools_async():
    from langchain_mcp_adapters.client import load_mcp_tools

    client = await _get_mcp_client_async()
    tools = await load_mcp_tools(client.session)
    return tools
