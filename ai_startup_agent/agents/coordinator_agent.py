"""
agents/coordinator_agent.py
Coordinator Agent — orchestrates all sub-agents in sequence.
Acts as the brain of the multi-agent pipeline.
"""

import uuid
from utils.memory import SharedMemory
from agents.market_agent import run_market_agent
from agents.competitor_agent import run_competitor_agent
from agents.validation_agent import run_validation_agent
from agents.business_model_agent import run_business_model_agent
from agents.financial_agent import run_financial_agent
from agents.pitch_deck_agent import run_pitch_deck_agent


def run_pipeline(startup_idea: str, progress_callback=None) -> dict:
    """
    Orchestrates the full multi-agent pipeline.

    Pipeline order:
    1. Market Agent      → market size, trends, audience
    2. Competitor Agent  → competitive landscape
    3. Validation Agent  → feasibility & risks (+ numeric score)
    4. Business Model    → revenue & GTM strategy
    5. Financial Agent   → projections & funding (+ chart data)
    6. Pitch Deck Agent  → downloadable .pptx pitch deck

    Args:
        startup_idea       : User's startup idea text
        progress_callback  : Optional callable(step, total, label) for UI updates

    Returns:
        dict with all agent outputs and session_id
    """

    # Create a unique session for this run
    session_id = str(uuid.uuid4())
    memory = SharedMemory(session_id)

    results = {"session_id": session_id}

    steps = [
        ("Market Research",         run_market_agent),
        ("Competitor Analysis",     run_competitor_agent),
        ("Startup Validation",      run_validation_agent),
        ("Business Model Strategy", run_business_model_agent),
        ("Financial Projections",   run_financial_agent),
        ("Pitch Deck Generation",   run_pitch_deck_agent),
    ]

    total = len(steps)

    for i, (label, agent_fn) in enumerate(steps, 1):
        if progress_callback:
            progress_callback(i, total, f"Running {label} Agent...")

        output = agent_fn(startup_idea, memory)

        key = label.lower().replace(" ", "_")
        results[key] = output

    # Attach full shared memory context (includes chart data, score, pptx)
    results["full_context"] = memory.get_all()
    results["feasibility_score"]   = memory.get("feasibility_score")
    results["financial_chart_data"] = memory.get("financial_chart_data")
    results["pitch_deck_pptx_b64"]  = memory.get("pitch_deck_pptx_b64")

    return results
