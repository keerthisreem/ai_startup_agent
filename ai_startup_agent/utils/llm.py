"""
utils/llm.py
Groq LLM client wrapper — used by all agents for reasoning.
Model: llama3-8b-8192 (free tier)
"""

import os
from pathlib import Path
from groq import Groq

# Manually load .env (dotenv has encoding issues on this system)
env_path = Path(__file__).resolve().parent.parent / ".env"
if env_path.exists():
    with open(env_path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if "=" in line and not line.startswith("#"):
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip())

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
MODEL = "llama-3.3-70b-versatile"

def call_llm(system_prompt: str, user_prompt: str, temperature: float = 0.7) -> str:
    """
    Call Groq LLM with a system + user prompt.

    Args:
        system_prompt : Role/instructions for the agent
        user_prompt   : The actual task/data to process
        temperature   : Creativity level (0.0 - 1.0)

    Returns:
        LLM response as a string
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user",   "content": user_prompt},
        ],
        temperature=temperature,
        max_tokens=2048,
    )
    return response.choices[0].message.content.strip()
