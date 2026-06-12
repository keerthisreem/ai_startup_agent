"""
agents/competitor_agent.py
Competitor Analysis Agent.
Uses Google Search MCP to find and analyze competitors.
"""

from mcp_tools.google_search import google_search, format_search_results
from utils.llm import call_llm
from utils.memory import SharedMemory

SYSTEM_PROMPT = """You are a Competitive Intelligence Analyst agent for a startup co-founder AI system.
Your job is to identify and analyze competitors for a given startup idea.

Always respond in this exact format:
## Competitor Landscape Overview
[Brief summary of the competitive space]

## Direct Competitors
[List 3-5 direct competitors with: Name | What they do | Strengths | Weaknesses]

## Indirect Competitors
[List 2-3 indirect competitors or substitutes]

## Competitive Gaps
[3 specific gaps or underserved areas the startup can exploit]

## Differentiation Strategies
[How the startup can differentiate from existing players]
"""


def run_competitor_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Runs the Competitor Analysis Agent.

    Steps:
    1. Use Google Search MCP to find competitors
    2. LLM analyzes and structures the findings
    3. Save to shared memory

    Args:
        startup_idea : The startup idea from user input
        memory       : SharedMemory instance for this session

    Returns:
        Structured competitor analysis as string
    """

    # ── Step 1: MCP Tool Calls ───────────────────────────────────────────────
    queries = [
        f"top competitors in {startup_idea} space 2024",
        f"best companies solving {startup_idea} problem",
        f"{startup_idea} startup alternatives and substitutes",
    ]

    all_results = []
    for query in queries:
        try:
            results = google_search(query, num_results=4)
            all_results.extend(results)
        except Exception as e:
            all_results.append({
                "title":   "Search Error",
                "link":    "",
                "snippet": str(e),
            })

    search_context = format_search_results(all_results)

    # ── Step 2: LLM Analysis ─────────────────────────────────────────────────
    market_research = memory.get("market_research") or "Not available yet."

    user_prompt = f"""
Startup Idea: {startup_idea}

Market Research Context:
{market_research}

Competitor Search Results:
{search_context}

Identify and analyze all competitors for this startup idea.
"""

    report = call_llm(SYSTEM_PROMPT, user_prompt, temperature=0.5)

    # ── Step 3: Save to Shared Memory ────────────────────────────────────────
    memory.save("competitor_analysis", report)

    return report
