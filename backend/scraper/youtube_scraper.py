import feedparser

YOUTUBE_CHANNELS = {
    "Gameranx": "https://www.youtube.com/feeds/videos.xml?channel_id=UCq6VFHwMzcMXbuKyG7SQYIg",
    "IGN": "https://www.youtube.com/feeds/videos.xml?channel_id=UCKy1dAqELo0zrOtPkf0eTMw",
    "MrBossFTW (GTA 6)": "https://www.youtube.com/feeds/videos.xml?channel_id=UCp1vASX-fg959vRc1xowqpw",
    "Esports Talk": "https://www.youtube.com/feeds/videos.xml?channel_id=UC0A0k2P-3U3fRMvszIGZJWA",
    "PlayStation": "https://www.youtube.com/feeds/videos.xml?channel_id=UC-2Y8dQb0S6DtpxNgAKoJKA",
}

def fetch_youtube_news(limit=5):
    news = []

    for name, url in YOUTUBE_CHANNELS.items():
        feed = feedparser.parse(url)

        for entry in feed.entries[:limit]:
            news.append({
                "channel": name,
                "title": entry.title,
                "link": entry.link,
                "published": entry.published
            })

    return news
