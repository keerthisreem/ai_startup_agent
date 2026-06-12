"""
agents/financial_agent.py
Financial Projections Agent.
Generates 3-year revenue forecasts, burn rate, and funding needs.
Also generates structured chart data for the UI.
"""

import json
import re
from utils.llm import call_llm
from utils.memory import SharedMemory

SYSTEM_PROMPT = """You are a Financial Analyst Agent for a startup co-founder AI system.
You create realistic financial projections and funding analysis for early-stage startups.

Always respond in this exact format:
## Assumptions
[Key assumptions driving the financial model]

## 3-Year Revenue Forecast
Year 1: [Revenue | Customers | MRR]
Year 2: [Revenue | Customers | MRR]
Year 3: [Revenue | Customers | MRR]

## Cost Projections
[Monthly burn rate breakdown by category for Year 1]

## Break-Even Analysis
[When does the startup break even and at what revenue?]

## Funding Requirements
[How much to raise | What stage (Pre-seed/Seed/Series A) | Use of funds breakdown]

## Key Financial Metrics
[MRR, ARR, Gross Margin, Churn Rate targets]

## Investor ROI Potential
[Projected valuation at exit | Multiple on investment | Timeline]
"""

CHART_PROMPT = """You are a data extraction agent. Based on the financial report below,
extract ONLY 3-year revenue projections as a JSON object.

Respond with ONLY valid JSON, no markdown, no explanation, in this exact format:
{"year1_revenue": <number in USD, no commas/symbols>, "year2_revenue": <number>, "year3_revenue": <number>,
 "year1_customers": <number>, "year2_customers": <number>, "year3_customers": <number>}

If exact numbers aren't given, make a reasonable estimate based on the report context. Always return valid numbers, never null.
"""


def run_financial_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Runs the Financial Projections Agent.
    Uses business model + all prior context from shared memory.
    Also generates structured chart data for visualization.

    Args:
        startup_idea : The startup idea from user input
        memory       : SharedMemory instance for this session

    Returns:
        Structured financial projections report as string
    """

    # ── Load full context from shared memory ─────────────────────────────────
    market_research  = memory.get("market_research")  or "Not available."
    business_model   = memory.get("business_model")   or "Not available."
    validation_report = memory.get("validation_report") or "Not available."

    # ── LLM Analysis ─────────────────────────────────────────────────────────
    user_prompt = f"""
Startup Idea: {startup_idea}

Market Research:
{market_research}

Business Model:
{business_model}

Validation Report:
{validation_report}

Generate realistic 3-year financial projections for this startup.
"""

    report = call_llm(SYSTEM_PROMPT, user_prompt, temperature=0.3)

    # ── Save to Shared Memory ─────────────────────────────────────────────────
    memory.save("financial_projections", report)

    # ── Generate structured chart data (second lightweight call) ─────────────
    try:
        chart_raw = call_llm(CHART_PROMPT, report, temperature=0.1)
        # Strip markdown fences if present
        chart_clean = re.sub(r"```json|```", "", chart_raw).strip()
        chart_data = json.loads(chart_clean)
        memory.save("financial_chart_data", chart_data)
    except Exception:
        # Fallback dummy data so the chart never breaks the UI
        memory.save("financial_chart_data", {
            "year1_revenue": 50000, "year2_revenue": 180000, "year3_revenue": 450000,
            "year1_customers": 500, "year2_customers": 2000, "year3_customers": 6000,
        })

    return report

