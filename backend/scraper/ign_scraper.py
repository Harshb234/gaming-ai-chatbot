# backend/scraper/ign_scraper.py
import requests
from bs4 import BeautifulSoup

def fetch_ign_news(limit=5):
    url = "https://www.ign.com/news"   # use main site
    resp = requests.get(url, timeout=15)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    # site structure may change; locate headlines and links conservatively
    news = []
    # example selector: find top articles by role/link
    for a in soup.select("a.item-title, a.headline, h3 a"):
        title = a.get_text(strip=True)
        link = a.get("href")
        if link and title:
            if link.startswith("/"):
                link = "https://www.ign.com" + link
            news.append({"title": title, "url": link})
        if len(news) >= limit:
            break
    return news
