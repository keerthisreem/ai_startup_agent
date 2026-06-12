# 🚀 AI Startup Co-Founder Agent

A Multi-Agent AI pipeline that evaluates startup ideas using Google Search MCP, Groq LLM, and MongoDB.

**Team:** KeerthiShree M (Lead), Keerthika R, Nagalakshmi A  
**College:** Sri Eshwar College of Engineering — ECE

---

## 📁 Project Structure

```
ai_startup_agent/
├── app.py                        # Main Streamlit UI
├── requirements.txt
├── .env.example                  # Copy to .env and fill keys
│
├── agents/
│   ├── coordinator_agent.py      # Orchestrates all agents
│   ├── market_agent.py           # 🔍 Market Research (Kiki's component)
│   ├── competitor_agent.py       # ⚔️ Competitor Analysis
│   ├── validation_agent.py       # ✅ Startup Validation
│   ├── business_model_agent.py   # 💼 Business Model
│   └── financial_agent.py        # 📊 Financial Projections
│
├── mcp_tools/
│   └── google_search.py          # Google Search MCP Tool
│
└── utils/
    ├── llm.py                    # Groq LLM client
    └── memory.py                 # MongoDB Shared Context Memory
```

---

## ⚙️ Setup

### 1. Clone & Install
```bash
git clone <your-repo>
cd ai_startup_agent
pip install -r requirements.txt
```

### 2. Set up .env
```bash
cp .env.example .env
```
Fill in:
```
GROQ_API_KEY=your_groq_api_key
GOOGLE_SEARCH_API_KEY=your_google_api_key
GOOGLE_CSE_ID=your_custom_search_engine_id
MONGODB_URI=mongodb://localhost:27017
MONGODB_DB=startup_agent
```

### 3. Get API Keys (all free)

| Key | Where to get |
|-----|-------------|
| `GROQ_API_KEY` | https://console.groq.com → Free tier |
| `GOOGLE_SEARCH_API_KEY` | https://console.cloud.google.com → Custom Search API |
| `GOOGLE_CSE_ID` | https://programmablesearchengine.google.com |
| MongoDB | Install locally or use MongoDB Atlas free tier |

### 4. Run
```bash
streamlit run app.py
```

---

## 🤖 Agent Pipeline

```
User Input (Startup Idea)
        ↓
  Coordinator Agent
   ↙      ↓      ↘
Market  Competitor  Validation
Agent    Agent      Agent
  ↘      ↓      ↙
   Shared Context (MongoDB)
        ↓
  Business Model Agent
        ↓
  Financial Agent
        ↓
   Final Report (Download)
```

---

## 🛠️ Tech Stack

- **Frontend/Backend:** Python Streamlit
- **LLM:** Groq API — llama3-8b-8192 (free)
- **Web Search:** Google Custom Search MCP
- **Memory:** MongoDB
- **Framework:** Custom Multi-Agent Pipeline
