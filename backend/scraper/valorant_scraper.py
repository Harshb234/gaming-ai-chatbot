import requests
from bs4 import BeautifulSoup

VAL_URL = "https://playvalorant.com/en-us/news/game-updates/"

def fetch_valorant_patchnotes(limit=5):
    try:
        r = requests.get(VAL_URL, timeout=10)
        r.raise_for_status()
    except Exception as e:
        print("Valorant error:", e)
        return []

    soup = BeautifulSoup(r.text, "html.parser")
    cards = soup.find_all("a", class_="VigilantCard-module--card--3Q6oc", limit=limit)

    notes = []

    for c in cards:
        title = c.find("span").text.strip()
        url = "https://playvalorant.com" + c.get("href")

        notes.append({
            "source": "Valorant Patch Notes",
            "title": title,
            "url": url
        })

    return notes
