"""
app.py - AI Startup Co-Founder Agent
"""
import streamlit as st
import re
import base64
import plotly.graph_objects as go
from datetime import datetime
from agents.coordinator_agent import run_pipeline

st.set_page_config(
    page_title="AI Startup Co-Founder",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, .stApp {
    background: #f5f4f1 !important;
    font-family: 'Inter', sans-serif !important;
}
#MainMenu, footer, header { visibility: hidden; }
section[data-testid="stSidebar"] { display: none !important; }

.block-container {
    max-width: 860px !important;
    padding: 32px 32px 60px !important;
    margin: 0 auto !important;
}

/* ── NAV ── */
.nav {
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 22px;
    background: #ffffff;
    border: 1px solid #e8e4de;
    border-radius: 12px;
    margin-bottom: 28px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.nav-logo {
    font-size: 0.95rem; font-weight: 500; color: #1a1a2e;
    display: flex; align-items: center; gap: 8px; letter-spacing: -0.2px;
}
.nav-logo span { color: #4f46e5; }
.nav-badge {
    font-size: 0.6rem; background: #ede9fe; color: #4f46e5;
    padding: 2px 8px; border-radius: 20px; font-weight: 500;
    border: 1px solid #c4b5fd;
}
.nav-stack { display: flex; gap: 6px; }
.nav-tag {
    font-size: 0.68rem; color: #6b7280;
    background: #f9f8f6; border: 1px solid #e5e2dc;
    padding: 4px 10px; border-radius: 6px;
}

/* ── HERO ── */
.hero {
    text-align: center;
    padding: 40px 24px 36px;
    background: #ffffff;
    border: 1px solid #e8e4de;
    border-radius: 12px;
    margin-bottom: 16px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.hero-tag {
    display: inline-flex; align-items: center; gap: 6px;
    font-size: 0.65rem; font-weight: 500; letter-spacing: 2px;
    text-transform: uppercase; color: #4f46e5;
    background: #ede9fe; border: 1px solid #c4b5fd;
    padding: 4px 14px; border-radius: 20px; margin-bottom: 18px;
}
.hero h1 {
    font-size: 2.1rem; font-weight: 500; line-height: 1.25;
    letter-spacing: -0.8px; color: #111827; margin-bottom: 10px;
}
.hero h1 em { font-style: normal; color: #4f46e5; }
.hero-sub {
    font-size: 0.875rem; color: #6b7280; line-height: 1.7; margin-bottom: 22px;
}
.badges { display: flex; flex-wrap: wrap; justify-content: center; gap: 8px; }
.badge {
    font-size: 0.72rem; color: #374151;
    background: #f3f4f6; border: 1px solid #e5e7eb;
    padding: 5px 12px; border-radius: 8px;
}

/* ── INPUT CARD ── */
.icard {
    background: #ffffff; border: 1px solid #e8e4de;
    border-radius: 12px; padding: 20px; margin-bottom: 12px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.clabel {
    font-size: 0.65rem; font-weight: 500; letter-spacing: 1.8px;
    text-transform: uppercase; color: #4f46e5; margin-bottom: 10px;
    display: flex; align-items: center; gap: 8px;
}
.clabel::after { content: ''; flex: 1; height: 1px; background: #e5e2dc; }

/* ── TEXTAREA ── */
.stTextArea > div > div > textarea {
    background: #fafaf8 !important;
    border: 1px solid #d1cdc7 !important;
    border-radius: 8px !important;
    color: #374151 !important;
    font-size: 0.875rem !important;
    line-height: 1.6 !important;
    padding: 12px 14px !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextArea > div > div > textarea:focus {
    border-color: #4f46e5 !important;
    box-shadow: 0 0 0 2px rgba(79,70,229,0.12) !important;
}
.stTextArea label { display: none !important; }
.stTextArea > div > div > textarea::placeholder { color: #9ca3af !important; }

/* ── ALL BUTTONS base (example buttons) ── */
.stButton > button {
    background: #fafaf8 !important;
    border: 1px solid #e5e2dc !important;
    color: #6b7280 !important;
    border-radius: 8px !important;
    font-size: 0.73rem !important;
    font-weight: 500 !important;
    padding: 9px 12px !important;
    width: 100% !important;
    transition: all 0.15s !important;
    white-space: normal !important;
    min-height: 38px !important;
    line-height: 1.4 !important;
    text-align: left !important;
}
.stButton > button:hover {
    border-color: #4f46e5 !important;
    color: #4f46e5 !important;
}

/* ── RUN BUTTON: styled via JS injection later ── */

/* ── PROGRESS ── */
.pcard {
    background: #ffffff; border: 1px solid #e8e4de;
    border-radius: 12px; padding: 20px; margin: 12px 0;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.ptitle {
    font-size: 0.65rem; font-weight: 500; color: #9ca3af;
    letter-spacing: 1.8px; text-transform: uppercase; margin-bottom: 14px;
    display: flex; align-items: center; gap: 8px;
}
.ptitle::after { content: ''; flex: 1; height: 1px; background: #e5e2dc; }
.step {
    display: flex; align-items: center; gap: 10px;
    padding: 9px 12px; border-radius: 8px; margin-bottom: 6px;
    font-size: 0.82rem;
}
.sd { background:#ede9fe; color:#4338ca; border:1px solid #c4b5fd; }
.sa { background:#eef2ff; color:#4f46e5; border:1px solid #a5b4fc; font-weight:500; }
.sw { background:#f9f8f6; color:#9ca3af; border:1px solid #e5e2dc; }

.stProgress > div > div > div > div {
    background: #4f46e5 !important;
}
.stProgress > div > div { background: #e5e7eb !important; }

/* ── RESULTS ── */
.rmeta {
    font-size: 0.75rem; color: #9ca3af;
    padding: 12px 0 16px; border-bottom: 1px solid #e8e4de; margin-bottom: 16px;
}
.rmeta span { color: #4f46e5; font-weight: 500; }

/* ── TABS ── */
.stTabs [data-baseweb="tab-list"] {
    background: #ffffff !important; border: 1px solid #e8e4de !important;
    border-radius: 10px !important; padding: 4px !important;
    gap: 2px !important; margin-bottom: 16px !important;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04) !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important; color: #9ca3af !important;
    border-radius: 7px !important; font-size: 0.75rem !important;
    font-weight: 500 !important; padding: 7px 13px !important;
    border: none !important;
}
.stTabs [aria-selected="true"] {
    background: #1a1a2e !important; color: #ffffff !important;
    font-weight: 500 !important;
}

/* ── REPORT CARD ── */
.rcard {
    background: #ffffff; border: 1px solid #e8e4de;
    border-radius: 12px; padding: 22px 24px;
    color: #4b5563; font-size: 0.86rem; line-height: 1.8;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
}
.rcard h2 {
    font-size: 0.72rem !important; font-weight: 500 !important;
    color: #4f46e5 !important; text-transform: uppercase !important;
    letter-spacing: 1px !important; margin: 16px 0 6px !important;
    padding-bottom: 5px !important; border-bottom: 1px solid #e8e4de !important;
}
.rcard h2:first-child { margin-top: 0 !important; }
.rcard strong { color: #1f2937; }
.rcard ul { padding-left: 16px; margin: 6px 0 10px; }
.rcard li { margin-bottom: 4px; }

/* ── DOWNLOADS ── */
.stDownloadButton > button {
    background: #ffffff !important; border: 1px solid #e8e4de !important;
    color: #4f46e5 !important; border-radius: 8px !important;
    font-size: 0.8rem !important; font-weight: 500 !important;
    padding: 10px 14px !important; width: 100% !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.04) !important;
}
.stDownloadButton > button:hover {
    border-color: #4f46e5 !important; background: #f5f3ff !important;
}

hr { border-color: #e8e4de !important; margin: 20px 0 !important; }
</style>
""", unsafe_allow_html=True)

# NAV
st.markdown("""
<div class="nav">
  <div class="nav-logo">🚀 Co-Founder <span>AI</span> <span class="nav-badge">BETA</span></div>
  <div class="nav-stack">
    <span class="nav-tag">Groq llama-3.3-70b</span>
    <span class="nav-tag">Google Search MCP</span>
    <span class="nav-tag">MongoDB</span>
  </div>
</div>""", unsafe_allow_html=True)

# HERO
st.markdown("""
<div class="hero">
  <span class="hero-tag">✨ Multi-Agent AI Pipeline</span>
  <h1>Validate your startup idea<br>with <em>AI co-founders</em></h1>
  <div class="hero-sub">Five specialized agents research your market, analyze competitors,<br>validate feasibility, and build financial projections — in minutes.</div>
  <div class="badges">
    <span class="badge">🔍 Market Research</span>
    <span class="badge">⚔️ Competitor Analysis</span>
    <span class="badge">✅ Validation</span>
    <span class="badge">💼 Business Model</span>
    <span class="badge">📊 Financials</span>
  </div>
</div>""", unsafe_allow_html=True)

# INPUT
st.markdown('<div class="icard"><span class="clabel">Your Startup Idea</span>', unsafe_allow_html=True)
if "idea_input" not in st.session_state:
    st.session_state["idea_input"] = ""

startup_idea = st.text_area("idea", label_visibility="collapsed",
    placeholder="Describe your startup idea… e.g. An AI platform that helps college students find internships based on their skills and resume…",
    height=110, key="idea_input")

st.markdown('<span class="clabel" style="margin-top:12px;display:block">Try an example</span>', unsafe_allow_html=True)
examples = [
    "AI internship matcher for college students in India using resume and skills",
    "Voice AI assistant for senior citizens in Indian regional languages",
    "Crop disease detector using smartphone photos for Indian farmers",
    "Hyperlocal kirana delivery app for tier-2 cities in India",
]

def _set_idea(text):
    st.session_state["idea_input"] = text

ec1, ec2 = st.columns(2)
for i, (col, ex) in enumerate(zip([ec1,ec2,ec1,ec2], examples)):
    with col:
        st.button(ex, key=f"e{i}", on_click=_set_idea, args=(ex,))

st.markdown('</div>', unsafe_allow_html=True)

# RUN BUTTON
st.markdown('<div style="margin:12px 0">', unsafe_allow_html=True)
run = st.button("🚀  Analyze My Startup Idea", use_container_width=True, key="runbtn")
st.markdown('</div>', unsafe_allow_html=True)

# Inject run button style via JS (targets button by its text content)
st.markdown("""
<script>
function styleRunButton() {
    const buttons = window.parent.document.querySelectorAll('button');
    buttons.forEach(btn => {
        if (btn.innerText.includes('Analyze My Startup Idea')) {
            btn.style.background = '#1a1a2e';
            btn.style.color = '#fff';
            btn.style.border = 'none';
            btn.style.fontSize = '0.9rem';
            btn.style.fontWeight = '500';
            btn.style.padding = '13px';
            btn.style.borderRadius = '10px';
        }
    });
}
styleRunButton();
setTimeout(styleRunButton, 300);
const observer = new MutationObserver(styleRunButton);
observer.observe(window.parent.document.body, {childList: true, subtree: true});
</script>
""", unsafe_allow_html=True)

STEPS = ["Market Research","Competitor Analysis","Startup Validation","Business Model Strategy","Financial Projections","Pitch Deck Generation"]

if run:
    if not startup_idea.strip():
        st.error("Please enter a startup idea first.")
    else:
        st.markdown('<div class="pcard"><div class="ptitle">Running Pipeline</div>', unsafe_allow_html=True)
        bar = st.progress(0)
        sp  = st.empty()

        def draw(a):
            h=""
            for i,s in enumerate(STEPS):
                c = "sd" if i<a else ("sa" if i==a else "sw")
                ic = "✓" if i<a else ("⟳" if i==a else "·")
                h += f'<div class="step {c}">{ic} {s}</div>'
            sp.markdown(h, unsafe_allow_html=True)

        draw(0)
        def prog(step,total,label):
            bar.progress(int(step/total*100)); draw(step-1)

        try:
            R = run_pipeline(startup_idea.strip(), progress_callback=prog)
            bar.progress(100); draw(6)
            st.session_state.update({"R":R,"Q":startup_idea.strip(),
                "T":datetime.now().strftime("%d %b %Y, %I:%M %p")})
        except Exception as e:
            st.error(f"Error: {e}")
        st.markdown('</div>', unsafe_allow_html=True)

# RESULTS
if "R" in st.session_state:
    R,Q,T = st.session_state["R"], st.session_state["Q"], st.session_state["T"]
    st.markdown("---")
    st.markdown(f'<div class="rmeta"><span>"{Q[:80]}{"…" if len(Q)>80 else ""}"</span><br>Completed · {T}</div>', unsafe_allow_html=True)

    TABS = [("🔍 Market","market_research"),("⚔️ Competitors","competitor_analysis"),
            ("✅ Validation","startup_validation"),("💼 Business","business_model_strategy"),
            ("📊 Financials","financial_projections"),("🎯 Pitch Deck","pitch_deck_generation")]

    def render_report(raw):
        h = re.sub(r'^## (.+)$',r'<h2>\1</h2>',raw,flags=re.MULTILINE)
        h = re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',h)
        h = re.sub(r'^[-•] (.+)$',r'<li>\1</li>',h,flags=re.MULTILINE)
        h = h.replace('\n\n','<br>').replace('\n','<br>')
        st.markdown(f'<div class="rcard">{h}</div>', unsafe_allow_html=True)

    for tab,(label,key) in zip(st.tabs([t[0] for t in TABS]),TABS):
        with tab:
            raw = R.get(key,"")

            # ── Validation tab: feasibility gauge ───────────────────────────
            if key == "startup_validation":
                score = R.get("feasibility_score")
                if score is not None:
                    fig = go.Figure(go.Indicator(
                        mode="gauge+number",
                        value=score,
                        domain={'x':[0,1],'y':[0,1]},
                        gauge={
                            'axis': {'range':[0,10], 'tickcolor':'#9ca3af', 'tickwidth':1},
                            'bar': {'color':'#4f46e5'},
                            'bgcolor': '#fafaf8',
                            'borderwidth': 0,
                            'steps': [
                                {'range':[0,4], 'color':'#fee2e2'},
                                {'range':[4,7], 'color':'#fef3c7'},
                                {'range':[7,10],'color':'#dcfce7'},
                            ],
                        },
                        number={'font':{'color':'#1f2937','size':40}},
                    ))
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        height=200,
                        margin=dict(l=20,r=20,t=30,b=10),
                        font={'color':'#6b7280'},
                    )
                    st.markdown('<div class="rcard" style="padding:8px 16px">', unsafe_allow_html=True)
                    st.markdown('<span class="clabel">Feasibility Score</span>', unsafe_allow_html=True)
                    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
                    st.markdown('</div>', unsafe_allow_html=True)
                    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)

            # ── Financials tab: revenue chart ────────────────────────────────
            if key == "financial_projections":
                cd = R.get("financial_chart_data")
                if cd:
                    years = ["Year 1","Year 2","Year 3"]
                    revs  = [cd.get("year1_revenue",0), cd.get("year2_revenue",0), cd.get("year3_revenue",0)]
                    custs = [cd.get("year1_customers",0), cd.get("year2_customers",0), cd.get("year3_customers",0)]

                    fig = go.Figure()
                    fig.add_trace(go.Bar(
                        x=years, y=revs, name="Revenue (USD)",
                        marker_color='#4f46e5',
                        text=[f"${v:,.0f}" for v in revs], textposition='outside',
                    ))
                    fig.update_layout(
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        height=260,
                        margin=dict(l=10,r=10,t=30,b=10),
                        font={'color':'#6b7280', 'size':12},
                        yaxis={'gridcolor':'#e5e7eb'},
                        xaxis={'gridcolor':'#e5e7eb'},
                        showlegend=False,
                        title={'text':'3-Year Revenue Projection','font':{'size':13,'color':'#4f46e5'}},
                    )
                    st.markdown('<div class="rcard" style="padding:12px 20px">', unsafe_allow_html=True)
                    st.plotly_chart(fig, use_container_width=True, config={'displayModeBar': False})
                    cust_str = "  •  ".join([f"{y}: {c:,.0f} customers" for y,c in zip(years,custs)])
                    st.markdown(f'<div style="font-size:0.75rem;color:#9ca3af;margin-top:-8px">{cust_str}</div>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                    st.markdown('<div style="height:12px"></div>', unsafe_allow_html=True)

            # ── Pitch Deck tab: special render ───────────────────────────────
            if key == "pitch_deck_generation":
                st.markdown(f'<div class="rcard">{raw or "Pitch deck not generated."}</div>', unsafe_allow_html=True)
                pptx_b64 = R.get("pitch_deck_pptx_b64")
                if pptx_b64:
                    pptx_bytes = base64.b64decode(pptx_b64)
                    st.markdown('<div style="height:14px"></div>', unsafe_allow_html=True)
                    st.download_button(
                        "🎯 Download Pitch Deck (.pptx)",
                        data=pptx_bytes,
                        file_name=f"pitch_deck_{Q[:15].replace(' ','_')}.pptx",
                        mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                        use_container_width=True,
                    )
                continue  # skip the default render below for this tab

            # ── Default report render ────────────────────────────────────────
            if raw:
                render_report(raw)
            else:
                st.markdown('<div class="rcard" style="color:#9ca3af">No output.</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<span class="clabel">Export Report</span>', unsafe_allow_html=True)

    SECS=[("1. Market Research","market_research"),("2. Competitor Analysis","competitor_analysis"),
          ("3. Startup Validation","startup_validation"),("4. Business Model","business_model_strategy"),
          ("5. Financial Projections","financial_projections")]

    pdf=f"""<!DOCTYPE html><html><head><meta charset="UTF-8"><style>
body{{font-family:Arial,sans-serif;max-width:740px;margin:40px auto;color:#1e293b;line-height:1.75;font-size:14px}}
.cover{{text-align:center;padding:48px 0 32px;border-bottom:3px solid #6366f1;margin-bottom:32px}}
.cover h1{{font-size:1.7rem;margin-bottom:6px}}.cover .dt{{color:#64748b;font-size:.85rem;margin-bottom:14px}}
.cover .idea{{background:#f8fafc;border-left:4px solid #6366f1;padding:12px 18px;border-radius:4px;text-align:left;font-style:italic;color:#334155;margin-top:14px}}
.sec{{margin-bottom:40px}}.sec-title{{font-size:1rem;font-weight:700;color:#6366f1;border-bottom:2px solid #e2e8f0;padding-bottom:6px;margin-bottom:14px}}
h2{{font-size:.9rem;font-weight:700;color:#1e293b;margin:14px 0 5px}}ul{{padding-left:18px}}li{{margin-bottom:3px}}
.foot{{text-align:center;color:#94a3b8;font-size:.72rem;border-top:1px solid #e2e8f0;padding-top:14px;margin-top:32px}}
</style></head><body>
<div class="cover"><h1>🚀 AI Startup Co-Founder Report</h1>
<div class="dt">{T}</div><div class="idea"><b>Startup Idea:</b> {Q}</div></div>"""

    for title,key in SECS:
        raw=R.get(key,"Not available.")
        h=re.sub(r'^## (.+)$',r'<h2>\1</h2>',raw,flags=re.MULTILINE)
        h=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',h)
        h=re.sub(r'^[-•] (.+)$',r'<li>\1</li>',h,flags=re.MULTILINE)
        h=h.replace('\n\n','<p>').replace('\n','<br>')
        pdf+=f'<div class="sec"><div class="sec-title">{title}</div>{h}</div>'
    pdf+=f'<div class="foot">AI Startup Co-Founder Agent · Sri Eshwar College of Engineering · ECE<br>Session: {R.get("session_id","")}</div></body></html>'

    md=f"# AI Startup Co-Founder Report\n\n**Idea:** {Q}\n**Date:** {T}\n\n---\n\n"
    for title,key in SECS:
        md+=f"## {title}\n\n{R.get(key,'')}\n\n---\n\n"

    d1,d2,d3=st.columns(3)
    with d1:
        st.download_button("📄 Download PDF (HTML)",pdf,
            file_name=f"report_{Q[:15].replace(' ','_')}.html",mime="text/html",use_container_width=True)
    with d2:
        st.download_button("📝 Download Markdown",md,
            file_name=f"report_{Q[:15].replace(' ','_')}.md",mime="text/markdown",use_container_width=True)
    with d3:
        pptx_b64 = R.get("pitch_deck_pptx_b64")
        if pptx_b64:
            st.download_button("🎯 Download Pitch Deck",base64.b64decode(pptx_b64),
                file_name=f"pitch_deck_{Q[:15].replace(' ','_')}.pptx",
                mime="application/vnd.openxmlformats-officedocument.presentationml.presentation",
                use_container_width=True)
    st.markdown('<div style="font-size:0.68rem;color:#9ca3af;margin-top:6px">💡 To save as PDF: open the HTML in Chrome → Ctrl+P → Save as PDF</div>', unsafe_allow_html=True)

st.markdown('<div style="text-align:center;padding:28px 0 4px;font-size:0.68rem;color:#c4c0b9">AI Startup Co-Founder Agent</div>', unsafe_allow_html=True)
