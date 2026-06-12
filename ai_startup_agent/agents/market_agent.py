"""
agents/market_agent.py
Market Research Agent — Kiki's component.
Uses Google Search MCP to research market size, trends, and target audience.
"""

from mcp_tools.google_search import google_search, format_search_results
from utils.llm import call_llm
from utils.memory import SharedMemory

SYSTEM_PROMPT = """You are a Market Research Analyst agent for a startup co-founder AI system.
Your job is to analyze market data gathered from web searches and produce structured market research.

Always respond in this exact format:
## Market Overview
[2-3 sentences on the overall market]

## Market Size & Growth
[TAM, SAM, SOM estimates if available, plus growth rate]

## Target Audience
[Primary customer segments with demographics]

## Key Market Trends
[3-5 bullet points on current trends]

## Market Opportunities
[2-3 specific opportunities for a new entrant]

## Market Risks
[2-3 risks or challenges in this market]
"""


def run_market_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Runs the Market Research Agent.

    Steps:
    1. Use Google Search MCP to gather market data
    2. Pass data + idea to Groq LLM for analysis
    3. Save result to shared memory
    4. Return structured report

    Args:
        startup_idea : The startup idea from user input
        memory       : SharedMemory instance for this session

    Returns:
        Structured market research report as string
    """

    # ── Step 1: MCP Tool Calls (Google Search) ──────────────────────────────
    queries = [
        f"{startup_idea} market size 2024",
        f"{startup_idea} target audience and customer segments",
        f"{startup_idea} industry trends and growth",
    ]

    all_results = []
    for query in queries:
        try:
            results = google_search(query, num_results=3)
            all_results.extend(results)
        except Exception as e:
            all_results.append({
                "title":   "Search Error",
                "link":    "",
                "snippet": str(e),
            })

    search_context = format_search_results(all_results)

    # ── Step 2: LLM Analysis ─────────────────────────────────────────────────
    user_prompt = f"""
Startup Idea: {startup_idea}

Web Search Results:
{search_context}

Based on the startup idea and the search results above, generate a detailed market research report.
"""

    report = call_llm(SYSTEM_PROMPT, user_prompt, temperature=0.5)

    # ── Step 3: Save to Shared Memory ────────────────────────────────────────
    memory.save("startup_idea", startup_idea)
    memory.save("market_research", report)
    memory.save("market_search_results", all_results)

    return report
