"""
agents/validation_agent.py
Startup Validation Agent.
Checks idea feasibility, risks, and viability using shared context.
Also extracts a numeric feasibility score for the UI gauge.
"""

import re
from utils.llm import call_llm
from utils.memory import SharedMemory

SYSTEM_PROMPT = """You are a Startup Validation Expert agent for a startup co-founder AI system.
You assess the feasibility, risks, and overall viability of a startup idea.

Always respond in this exact format:
## Feasibility Score
[Score out of 10 with one-line justification. Always state the score as a single number like "7/10" at the start of this section.]

## Problem Validation
[Is the problem real and significant? Evidence?]

## Solution Fit
[Does the proposed solution effectively address the problem?]

## Key Risks
[Top 5 risks ranked by severity: Risk | Severity (High/Med/Low) | Mitigation]

## Validation Checklist
[List 5-7 things the founder should validate before building]

## Overall Verdict
[Go / Proceed with Caution / Pivot — with clear reasoning]
"""


def _extract_score(report: str) -> int:
    """Extract a 0-10 feasibility score from the report text."""
    # Look for patterns like "7/10", "Score: 7", "7 out of 10"
    match = re.search(r"(\d{1,2})\s*(?:/|out of)\s*10", report, re.IGNORECASE)
    if match:
        score = int(match.group(1))
        return max(0, min(10, score))
    return 6  # neutral fallback


def run_validation_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Runs the Startup Validation Agent.
    Uses market research + competitor analysis from shared memory.

    Args:
        startup_idea : The startup idea from user input
        memory       : SharedMemory instance for this session

    Returns:
        Structured validation report as string
    """

    # ── Load context from shared memory ─────────────────────────────────────
    market_research     = memory.get("market_research")     or "Not available."
    competitor_analysis = memory.get("competitor_analysis") or "Not available."

    # ── LLM Analysis ─────────────────────────────────────────────────────────
    user_prompt = f"""
Startup Idea: {startup_idea}

Market Research:
{market_research}

Competitor Analysis:
{competitor_analysis}

Validate this startup idea thoroughly.
"""

    report = call_llm(SYSTEM_PROMPT, user_prompt, temperature=0.4)

    # ── Save to Shared Memory ─────────────────────────────────────────────────
    memory.save("validation_report", report)
    memory.save("feasibility_score", _extract_score(report))

    return report
