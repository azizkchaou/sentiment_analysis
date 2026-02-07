import requests
from bs4 import BeautifulSoup
from datetime import datetime

def fetch_tustex_articles():
    url = "https://www.tustex.com"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = []
    for item in soup.select("a"):
        title = item.get_text(strip=True)
        link = item.get("href")

        if title and link:
            articles.append({
                "source": "tustex",
                "url": link,
                "title": title,
                "text": "",
                "published_at": datetime.utcnow().isoformat()
            })
    return articles
