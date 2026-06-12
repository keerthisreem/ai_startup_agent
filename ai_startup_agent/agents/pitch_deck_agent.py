"""
agents/pitch_deck_agent.py
Pitch Deck Generator Agent (6th agent in the pipeline).
Converts all prior agent outputs into a downloadable .pptx pitch deck.
"""

import re
from io import BytesIO
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

from utils.llm import call_llm
from utils.memory import SharedMemory

# ── Color palette (Midnight Executive) ────────────────────────────────────────
NAVY   = RGBColor(0x1E, 0x27, 0x61)
ICE    = RGBColor(0xCA, 0xDC, 0xFC)
WHITE  = RGBColor(0xFF, 0xFF, 0xFF)
SLATE  = RGBColor(0x47, 0x55, 0x69)
ACCENT = RGBColor(0x63, 0x66, 0xF1)

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

SUMMARY_PROMPT = """You are a Pitch Deck Copywriter. Given a section of a startup analysis report,
condense it into 3-5 short bullet points (max 12 words each) suitable for a pitch deck slide.
Respond with ONLY the bullet points, one per line, no numbering, no markdown symbols, no extra text."""


def _summarize(text: str) -> list[str]:
    """Use LLM to condense a report section into short bullet points."""
    if not text or text.strip() == "":
        return ["No data available"]
    try:
        raw = call_llm(SUMMARY_PROMPT, text, temperature=0.3)
        lines = [l.strip("-•* ").strip() for l in raw.split("\n") if l.strip()]
        return lines[:5] if lines else ["No data available"]
    except Exception:
        return ["No data available"]


def _add_blank_slide(prs, bg_color=None):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank layout
    if bg_color:
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = bg_color
    return slide


def _add_title(slide, text, color=WHITE, size=40, top=Inches(0.5), left=Inches(0.7)):
    tb = slide.shapes.add_textbox(left, top, SLIDE_W - Inches(1.4), Inches(1.2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = color
    run.font.name = "Calibri"
    return tb


def _add_bullets(slide, bullets, left=Inches(0.9), top=Inches(1.9), width=Inches(11.5), color=NAVY, size=18):
    tb = slide.shapes.add_textbox(left, top, width, Inches(4.8))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        run = p.add_run()
        run.text = f"●  {bullet}"
        run.font.size = Pt(size)
        run.font.color.rgb = color
        run.font.name = "Calibri"
        p.space_after = Pt(14)
    return tb


def _add_label(slide, text, top, left=Inches(0.7), color=ACCENT):
    tb = slide.shapes.add_textbox(left, top, Inches(6), Inches(0.4))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = text.upper()
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = color
    run.font.name = "Calibri"
    return tb


def build_pitch_deck(startup_idea: str, memory: SharedMemory) -> bytes:
    """
    Builds a pitch deck (.pptx) from all agent outputs in shared memory.

    Args:
        startup_idea : The original startup idea
        memory       : SharedMemory with all prior agent outputs

    Returns:
        Raw bytes of the generated .pptx file
    """
    market       = memory.get("market_research")       or ""
    competitors  = memory.get("competitor_analysis")    or ""
    validation   = memory.get("validation_report")      or ""
    business     = memory.get("business_model")         or ""
    financials   = memory.get("financial_projections")  or ""
    score        = memory.get("feasibility_score")
    chart_data   = memory.get("financial_chart_data")   or {}

    prs = Presentation()
    prs.slide_width  = SLIDE_W
    prs.slide_height = SLIDE_H

    # ── Slide 1: Title ────────────────────────────────────────────────────────
    s = _add_blank_slide(prs, NAVY)
    tb = s.shapes.add_textbox(Inches(1), Inches(2.4), Inches(11.3), Inches(2))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = startup_idea[:90] + ("..." if len(startup_idea) > 90 else "")
    run.font.size = Pt(40)
    run.font.bold = True
    run.font.color.rgb = WHITE
    run.font.name = "Calibri"

    p2 = tf.add_paragraph()
    run2 = p2.add_run()
    run2.text = "AI-Generated Startup Pitch Deck"
    run2.font.size = Pt(18)
    run2.font.color.rgb = ICE
    run2.font.name = "Calibri"
    p2.space_before = Pt(20)

    # ── Slide 2: Market Opportunity ──────────────────────────────────────────
    s = _add_blank_slide(prs, WHITE)
    _add_label(s, "The Opportunity", Inches(0.6))
    _add_title(s, "Market Opportunity", color=NAVY, size=34, top=Inches(1.0))
    _add_bullets(s, _summarize(market), top=Inches(2.0))

    # ── Slide 3: Competitive Landscape ───────────────────────────────────────
    s = _add_blank_slide(prs, WHITE)
    _add_label(s, "The Landscape", Inches(0.6))
    _add_title(s, "Competitive Landscape", color=NAVY, size=34, top=Inches(1.0))
    _add_bullets(s, _summarize(competitors), top=Inches(2.0))

    # ── Slide 4: Validation & Feasibility ────────────────────────────────────
    s = _add_blank_slide(prs, NAVY)
    _add_label(s, "Why It Works", Inches(0.6), color=ICE)
    _add_title(s, "Validation & Feasibility", color=WHITE, size=34, top=Inches(1.0))

    # Score callout box
    if score is not None:
        box = s.shapes.add_textbox(Inches(0.9), Inches(2.0), Inches(2.8), Inches(1.8))
        tf = box.text_frame
        p = tf.paragraphs[0]
        run = p.add_run()
        run.text = f"{score}/10"
        run.font.size = Pt(60)
        run.font.bold = True
        run.font.color.rgb = ICE
        run.font.name = "Calibri"
        p.alignment = PP_ALIGN.CENTER

        p2 = tf.add_paragraph()
        run2 = p2.add_run()
        run2.text = "FEASIBILITY SCORE"
        run2.font.size = Pt(12)
        run2.font.color.rgb = WHITE
        run2.font.name = "Calibri"
        p2.alignment = PP_ALIGN.CENTER

    _add_bullets(s, _summarize(validation), left=Inches(4.0), width=Inches(8.5), top=Inches(2.0), color=WHITE)

    # ── Slide 5: Business Model ───────────────────────────────────────────────
    s = _add_blank_slide(prs, WHITE)
    _add_label(s, "How We Make Money", Inches(0.6))
    _add_title(s, "Business Model & GTM", color=NAVY, size=34, top=Inches(1.0))
    _add_bullets(s, _summarize(business), top=Inches(2.0))

    # ── Slide 6: Financial Projections ───────────────────────────────────────
    s = _add_blank_slide(prs, WHITE)
    _add_label(s, "The Numbers", Inches(0.6))
    _add_title(s, "Financial Projections", color=NAVY, size=34, top=Inches(1.0))

    # Revenue callouts
    if chart_data:
        years = [
            ("Year 1", chart_data.get("year1_revenue", 0)),
            ("Year 2", chart_data.get("year2_revenue", 0)),
            ("Year 3", chart_data.get("year3_revenue", 0)),
        ]
        col_w = Inches(3.6)
        for i, (label, rev) in enumerate(years):
            left = Inches(0.9 + i * 4.0)
            box = s.shapes.add_textbox(left, Inches(2.0), col_w, Inches(1.8))
            tf = box.text_frame
            p = tf.paragraphs[0]
            run = p.add_run()
            run.text = f"${rev:,.0f}"
            run.font.size = Pt(32)
            run.font.bold = True
            run.font.color.rgb = ACCENT
            run.font.name = "Calibri"

            p2 = tf.add_paragraph()
            run2 = p2.add_run()
            run2.text = f"{label} Revenue"
            run2.font.size = Pt(13)
            run2.font.color.rgb = SLATE
            run2.font.name = "Calibri"

    _add_bullets(s, _summarize(financials), top=Inches(4.0), size=16)

    # ── Slide 7: Thank You / Ask ─────────────────────────────────────────────
    s = _add_blank_slide(prs, NAVY)
    tb = s.shapes.add_textbox(Inches(1), Inches(2.8), Inches(11.3), Inches(2))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = "Thank You"
    run.font.size = Pt(48)
    run.font.bold = True
    run.font.color.rgb = WHITE
    run.font.name = "Calibri"

    p2 = tf.add_paragraph()
    run2 = p2.add_run()
    run2.text = "Generated by AI Startup Co-Founder Agent"
    run2.font.size = Pt(16)
    run2.font.color.rgb = ICE
    run2.font.name = "Calibri"
    p2.space_before = Pt(16)

    # ── Export to bytes ──────────────────────────────────────────────────────
    buf = BytesIO()
    prs.save(buf)
    buf.seek(0)
    return buf.read()


def run_pitch_deck_agent(startup_idea: str, memory: SharedMemory) -> str:
    """
    Pipeline-compatible wrapper. Builds the pitch deck and stores the
    raw pptx bytes (base64) in shared memory for the UI to download.

    Returns a short status string (used as the "report" for this agent).
    """
    import base64
    try:
        pptx_bytes = build_pitch_deck(startup_idea, memory)
        memory.save("pitch_deck_pptx_b64", base64.b64encode(pptx_bytes).decode("utf-8"))
        return "✅ Pitch deck generated successfully (7 slides). Download it from the Export section below."
    except Exception as e:
        return f"⚠️ Pitch deck generation failed: {e}"
