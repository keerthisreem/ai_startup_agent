"""
agents/business_model_agent.py
Business Model Agent.
Generates revenue models, pricing strategy, and GTM plan.
"""

from utils.llm import call_llm
from utils.memory import SharedMemory

SYSTEM_PROMPT = """You are a Business Strategy Agent for a startup co-founder AI system.
You design business models, revenue strategies, and go-to-market plans.

Always respond in this exact format:
## Business Model Type
[e.g., SaaS / Marketplace / Freemium / B2B / D2C — with justification]

## Revenue Streams
[List all monetization methods with pricing examples]

## Pricing Strategy
[Recommended pricing tiers with amounts]

## Go-To-Market Strategy
[Phase 1, Phase 2, Phase 3 rollout plan]

## Key Partnerships
[Strategic partners, distribution channels, integrations needed]

## Cost Structure
[Major cost centers: tech, marketing, operations, team]

## Unit Economics
[Estimated CAC, LTV, LTV:CAC ratio, payback period]
"""


def run_business_model_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Runs the Business Model Agent.
    Uses all prior agent outputs from shared memory.

    Args:
        startup_idea : The startup idea from user input
        memory       : SharedMemory instance for this session

    Returns:
        Structured business model report as string
    """

    # ── Load full context from shared memory ─────────────────────────────────
    market_research     = memory.get("market_research")     or "Not available."
    competitor_analysis = memory.get("competitor_analysis") or "Not available."
    validation_report   = memory.get("validation_report")   or "Not available."

    # ── LLM Analysis ─────────────────────────────────────────────────────────
    user_prompt = f"""
Startup Idea: {startup_idea}

Market Research:
{market_research}

Competitor Analysis:
{competitor_analysis}

Validation Report:
{validation_report}

Design a comprehensive business model and go-to-market strategy.
"""

    report = call_llm(SYSTEM_PROMPT, user_prompt, temperature=0.6)

    # ── Save to Shared Memory ─────────────────────────────────────────────────
    memory.save("business_model", report)

    return report
