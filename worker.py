import requests
import time
import os
import datetime

APP_URL = os.getenv("APP_URL")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

BIG_COMPANIES = ["Apple", "Microsoft", "Amazon", "NVIDIA", "Google", "Meta"]

def fetch_global_news():
    url = "https://newsapi.org/v2/top-headlines"
    params = {
        "language": "en",
        "category": "business",
        "apiKey": NEWS_API_KEY
    }
    r = requests.get(url, params=params, timeout=10)
    return r.json().get("articles", [])

def detect_signal(article):
    for big in BIG_COMPANIES:
        if big.lower() in article["title"].lower():
            return {
                "time": datetime.datetime.utcnow().isoformat(),
                "company": big,
                "score": 78,
                "description": article["title"]
            }
    return None

while True:
    try:
        articles = fetch_global_news()
        for a in articles:
            requests.post(
                f"{APP_URL}/internal/push",
                json={"type": "news", "data": {
                    "time": a["publishedAt"],
                    "headline": a["title"],
                    "source": a["source"]["name"]
                }}
            )

            signal = detect_signal(a)
            if signal:
                requests.post(
                    f"{APP_URL}/internal/push",
                    json={"type": "alert", "data": signal}
                )

        time.sleep(120)
    except Exception:
        time.sleep(30)
