# 🚀 AI Startup Co-Founder Agent

An intelligent multi-agent AI pipeline that validates startup ideas by running six specialized agents in sequence — delivering market research, competitor analysis, feasibility scoring, business model strategy, financial projections, and a downloadable pitch deck in minutes.

---

## ✨ Features

- **6 Specialized AI Agents** working in a coordinated pipeline
- **Market Research** — market size, trends, and target audience
- **Competitor Analysis** — competitive landscape and positioning
**Startup Validation** — feasibility scoring with a visual gauge (0–10)
- **Business Model Strategy** — revenue streams and GTM strategy
- **Financial Projections** — 3-year revenue and customer growth charts
- **Pitch Deck Generation** — auto-generated downloadable `.pptx` file
- **Export Options** — download report as HTML or Markdown
- **Shared Memory** — all agents share context via a session-based memory layer

---

## 🛠 Tech Stack

| Layer | Technology |
|---|---|
| LLM | Groq `llama-3.3-70b-versatile` |
| UI | Streamlit |
| Memory | MongoDB |
| Search | Google Search MCP |
| Slides | python-pptx |
| Charts | Plotly |

---

## 📁 Project Structure

```
ai_startup_agent/
├── agents/
│   ├── coordinator_agent.py     # Orchestrates the full pipeline
│   ├── market_agent.py          # Market research agent
│   ├── competitor_agent.py      # Competitor analysis agent
│   ├── validation_agent.py      # Feasibility validation agent
│   ├── business_model_agent.py  # Business model agent
│   ├── financial_agent.py       # Financial projections agent
│   └── pitch_deck_agent.py      # Pitch deck generation agent
├── utils/
│   ├── llm.py                   # Groq LLM client wrapper
│   └── memory.py                # Shared memory (MongoDB)
├── mcp_tools/
│   └── google_search.py         # Google Search MCP tool
├── app.py                       # Streamlit frontend
├── requirements.txt
└── .env.example
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/keerthisreem/ai_startup_agent.git
cd ai_startup_agent/ai_startup_agent
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Configure environment variables

Create a `.env` file in the project root:
```
GROQ_API_KEY=your_groq_api_key_here
MONGO_URI=your_mongodb_connection_string_here
```

Get your free Groq API key at [console.groq.com](https://console.groq.com)

### 4. Run the app
```bash
python -m streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## 🚀 How It Works

1. Enter your startup idea in the text box
2. Click **Analyze My Startup Idea**
3. The coordinator agent runs all 6 agents in sequence
4. Results appear in tabbed sections with charts and scores
5. Download the full report or pitch deck

---

## 👥 Team

| Name | Roll No |
|---|---|
| Keerthisree M | 24EC074 |
| Keerthika R | 24EC073 |
| Nagalakshmi A | 24EC100 |

---

## 📄 License

This project is for educational purposes.
