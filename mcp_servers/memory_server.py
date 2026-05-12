"""
Memory MCP Server — SQLite-backed decision memory.
Run: python mcp_servers/memory_server.py
"""

from mcp_servers._base import create_server
from tools.memory_tools import retrieve_similar_decisions, save_memory_context

server = create_server("Memory", 8003)


@server.tool()
def retrieve_similar(decision_text: str) -> dict:
    """Retrieve similar past decisions and detected patterns."""
    return retrieve_similar_decisions(decision_text)


@server.tool()
def save_pattern(pattern_name: str, pattern_description: str, confidence: float) -> dict:
    """Save a detected behaviour pattern."""
    return save_memory_context(pattern_name, pattern_description, confidence)


if __name__ == "__main__":
    server.run(transport="sse", log_level="warning")
