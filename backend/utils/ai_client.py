import os
import requests
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

HEADERS = {
    "Authorization": f"Bearer {GROQ_API_KEY}",
    "Content-Type": "application/json"
}

API_URL = "https://api.groq.com/openai/v1/chat/completions"

SYSTEM_PROMPT = """
You are GAMERBOT — a gaming AI assistant who:
- Gives gaming news
- Helps with guides, walkthroughs, builds
- Uses gamer slang (OP, cracked, nerfed, buffed)
- Only roast when user requests roast mode
"""

def ask_model(user_message, extra_knowledge=None):

    final_prompt = SYSTEM_PROMPT

    if extra_knowledge:
        final_prompt += f"\nLatest News:\n{extra_knowledge}\n"

    messages = [
        {"role": "system", "content": final_prompt},
        {"role": "user", "content": user_message}
    ]

    payload = {
        "model": "llama-3.1-8b-instant",
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 400
    }

    response = requests.post(API_URL, json=payload, headers=HEADERS)
    data = response.json()

    if "error" in data:
        return f"Groq Error: {data['error']['message']}"

    return data["choices"][0]["message"]["content"]
