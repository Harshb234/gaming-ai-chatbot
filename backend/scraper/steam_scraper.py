import feedparser

def fetch_steam_patchnotes(app_id: str, limit=5):
    """
    Fetch latest Steam patch notes using Steam RSS feed.
    Example App IDs:
    - CS2: 730
    - PUBG: 578080
    - Apex Legends: 1172470
    """
    feed_url = f"https://store.steampowered.com/feeds/patchnotes/{app_id}/"
    feed = feedparser.parse(feed_url)

    notes = []

    for entry in feed.entries[:limit]:
        notes.append({
            "source": "Steam Patch Notes",
            "game": app_id,
            "title": entry.title,
            "url": entry.link,
            "published": entry.published
        })

    return notes
