# backend/main.py

import sys, os

# Ensure correct import paths
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI
from pydantic import BaseModel

# CORS Middleware
from fastapi.middleware.cors import CORSMiddleware

# Scrapers
from scraper.ign_scraper import fetch_ign_news
from scraper.youtube_scraper import fetch_youtube_news

# AI Engine
from utils.ai_client import ask_model
from utils.news_combiner import get_combined_news, convert_news_to_summary

# Guide Loader
from utils.guide_loader import list_guides, load_guide, search_guides

# Personality Modes
from utils.personalities import PERSONALITY_PRESETS

import uvicorn


# ---------------------------
#     FASTAPI APP SETUP
# ---------------------------
app = FastAPI(title="Gaming AI Bot - Backend")

# Allow frontend connection (Next.js)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # during development allow all
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# ---------------------------
#     CHAT ENDPOINT
# ---------------------------
class Message(BaseModel):
    text: str
    include_news: bool = False
    mode: str = "normal"   # personality (normal/toxic/roast/hype/coach)


@app.post("/chat")
def chat_endpoint(msg: Message):
    extra_context = None

    # ---------------------------
    # 1. GUIDE MATCHING
    # ---------------------------
    guide_keywords = ["guide", "walkthrough", "loadout", "build", "tips", "weapons"]

    if any(word in msg.text.lower() for word in guide_keywords):
        matches = search_guides(msg.text)
        if matches:
            extra_context = matches[0]["content"]

    # ---------------------------
    # 2. NEWS CONTEXT
    # ---------------------------
    if msg.include_news:
        try:
            combined_news = get_combined_news(limit=3)
            extra_context = convert_news_to_summary(combined_news)
        except Exception as e:
            print("News combine error:", e)
            extra_context = None

    # ---------------------------
    # 3. PERSONALITY MODE
    # ---------------------------
    personality_prompt = PERSONALITY_PRESETS.get(msg.mode, "")

    full_prompt = f"""
Personality mode: {msg.mode}

Personality instructions:
{personality_prompt}

User message:
{msg.text}

Extra context (guides/news):
{extra_context if extra_context else "None"}
"""

    # ---------------------------
    # 4. AI MODEL INFERENCE
    # ---------------------------
    reply = ask_model(full_prompt)

    return {"reply": reply}


# ---------------------------
#   YOUTUBE NEWS ENDPOINT
# ---------------------------
@app.get("/youtube")
def youtube_news():
    return fetch_youtube_news()


# ---------------------------
#   LIST ALL GUIDE FILES
# ---------------------------
@app.get("/guides")
def get_guides():
    return list_guides()


# ---------------------------
#   LOAD SPECIFIC GUIDE FILE
# ---------------------------
@app.get("/guides/{filename}")
def get_guide(filename: str):
    content = load_guide(filename)
    if content:
        return {"file": filename, "content": content}
    return {"error": "Guide not found"}


# ---------------------------
#   SEARCH GUIDES FOR KEYWORD
# ---------------------------
@app.get("/guides/search/{keyword}")
def search_guide(keyword: str):
    return search_guides(keyword)


# ---------------------------
#   LOCAL DEVELOPMENT ENTRY
# ---------------------------
if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
