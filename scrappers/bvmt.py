import requests
from bs4 import BeautifulSoup
from datetime import datetime

def fetch_bvmt_articles():
    url = "https://www.bvmt.com.tn/fr/actualites-emetteurs"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = []
    for row in soup.select("a"):
        title = row.get_text(strip=True)
        link = row.get("href")

        if title and link:
            articles.append({
                "source": "bvmt",
                "url": link,
                "title": title,
                "text": "",
                "published_at": datetime.utcnow().isoformat()
            })
    return articles
