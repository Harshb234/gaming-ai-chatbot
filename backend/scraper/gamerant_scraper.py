import requests
from bs4 import BeautifulSoup

GR_URL = "https://gamerant.com/gaming-news/"

def fetch_gamerant_news(limit=5):
    try:
        response = requests.get(GR_URL, timeout=10)
        response.raise_for_status()
    except Exception as e:
        print("GameRant request error:", e)
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    articles = soup.find_all("article", limit=limit)
    news = []

    for a in articles:
        title_tag = a.find("h3")
        link_tag = a.find("a")

        if not title_tag or not link_tag:
            continue

        title = title_tag.text.strip()
        url = link_tag.get("href")

        # Some GameRant URLs are relative
        if url.startswith("/"):
            url = "https://gamerant.com" + url

        news.append({
            "source": "GameRant",
            "title": title,
            "url": url
        })

    return news
