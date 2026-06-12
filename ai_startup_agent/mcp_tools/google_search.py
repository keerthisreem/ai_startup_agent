"""
mcp_tools/google_search.py
MCP-style Google Custom Search tool used by Market and Competitor agents.
"""

import os
import requests
from dotenv import load_dotenv

load_dotenv()

GOOGLE_API_KEY = os.getenv("GOOGLE_SEARCH_API_KEY")
GOOGLE_CSE_ID  = os.getenv("GOOGLE_CSE_ID")


def google_search(query: str, num_results: int = 5) -> list[dict]:
    """
    MCP Tool: Search the web using Google Custom Search API.

    Args:
        query       : Search query string
        num_results : Number of results to return (max 10)

    Returns:
        List of dicts with keys: title, link, snippet
    """
    if not GOOGLE_API_KEY or not GOOGLE_CSE_ID:
        raise ValueError(
            "Missing GOOGLE_SEARCH_API_KEY or GOOGLE_CSE_ID in .env"
        )

    url = "https://www.googleapis.com/customsearch/v1"
    params = {
        "key": GOOGLE_API_KEY,
        "cx":  GOOGLE_CSE_ID,
        "q":   query,
        "num": min(num_results, 10),
    }

    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()

    results = []
    for item in data.get("items", []):
        results.append({
            "title":   item.get("title", ""),
            "link":    item.get("link", ""),
            "snippet": item.get("snippet", ""),
        })

    return results


def format_search_results(results: list[dict]) -> str:
    """Convert search result list into a readable string for LLM context."""
    if not results:
        return "No search results found."

    formatted = []
    for i, r in enumerate(results, 1):
        formatted.append(
            f"{i}. {r['title']}\n"
            f"   URL: {r['link']}\n"
            f"   {r['snippet']}\n"
        )
    return "\n".join(formatted)


# MCP Tool definition (follows MCP spec format)
MCP_TOOL_DEFINITION = {
    "name": "google_search",
    "description": "Search the web using Google Custom Search. Use for market research, competitor discovery, and trend analysis.",
    "input_schema": {
        "type": "object",
        "properties": {
            "query": {
                "type": "string",
                "description": "The search query"
            },
            "num_results": {
                "type": "integer",
                "description": "Number of results (1-10)",
                "default": 5
            }
        },
        "required": ["query"]
    }
}
