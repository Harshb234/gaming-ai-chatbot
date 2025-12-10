import requests
from bs4 import BeautifulSoup

COD_URL = "https://www.callofduty.com/blog"

def fetch_cod_patchnotes(limit=5):
    try:
        r = requests.get(COD_URL, timeout=10)
        r.raise_for_status()
    except Exception as e:
        print("COD error:", e)
        return []

    soup = BeautifulSoup(r.text, "html.parser")
    articles = soup.find_all("a", class_="articleLink", limit=limit)

    notes = []

    for a in articles:
        title = a.text.strip()
        url = "https://www.callofduty.com" + a.get("href")

        notes.append({
            "source": "Call of Duty",
            "title": title,
            "url": url
        })

    return notes
