from scraper.gamerant_scraper import fetch_gamerant_news
from scraper.ign_scraper import fetch_ign_news
from scraper.youtube_scraper import fetch_youtube_news
from scraper.steam_scraper import fetch_steam_patchnotes
from scraper.valorant_scraper import fetch_valorant_patchnotes
from scraper.cod_scraper import fetch_cod_patchnotes


def get_combined_news(limit=3):
    news_data = []

    # ------------------------
    # IGN NEWS
    # ------------------------
    try:
        ign = fetch_ign_news()[:limit]
        for n in ign:
            news_data.append({
                "source": "IGN",
                "title": n.get("title"),
                "url": n.get("url")
            })
    except Exception as e:
        print("IGN error:", e)

    # ------------------------
    # YOUTUBE NEWS
    # ------------------------
    try:
        yt = fetch_youtube_news(limit=limit)
        for item in yt:
            news_data.append({
                "source": item.get("channel"),
                "title": item.get("title"),
                "url": item.get("link")
            })
    except Exception as e:
        print("YouTube error:", e)

    # ------------------------
    # GAMERANT NEWS
    # ------------------------
    try:
        gr = fetch_gamerant_news(limit=limit)
        for item in gr:
            news_data.append({
                "source": "GameRant",
                "title": item.get("title"),
                "url": item.get("url")
            })
    except Exception as e:
        print("GameRant error:", e)

    # ------------------------
    # VALORANT PATCH NOTES
    # ------------------------
    try:
        val = fetch_valorant_patchnotes(limit=limit)
        for item in val:
            news_data.append({
                "source": "Valorant Patch Notes",
                "title": item.get("title"),
                "url": item.get("url")
            })
    except Exception as e:
        print("Valorant error:", e)

    # ------------------------
    # CALL OF DUTY PATCH NOTES
    # ------------------------
    try:
        cod = fetch_cod_patchnotes(limit=limit)
        for item in cod:
            news_data.append({
                "source": "Call of Duty",
                "title": item.get("title"),
                "url": item.get("url")
            })
    except Exception as e:
        print("COD error:", e)

    # ------------------------
    # STEAM PATCH NOTES (Example: CS2 app_id=730)
    # ------------------------
    try:
        steam = fetch_steam_patchnotes(app_id="730", limit=limit)
        for item in steam:
            news_data.append({
                "source": "Steam Patch Notes (CS2)",
                "title": item.get("title"),
                "url": item.get("url")
            })
    except Exception as e:
        print("Steam error:", e)

    return news_data


def convert_news_to_summary(news_list):
    if not news_list:
        return None

    lines = []
    for n in news_list:
        lines.append(f"- [{n['source']}] {n['title']} ({n['url']})")

    return "\n".join(lines)
