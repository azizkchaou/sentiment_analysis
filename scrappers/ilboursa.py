import requests
from bs4 import BeautifulSoup
from datetime import datetime

def fetch_ilboursa_articles():
    url = "https://www.ilboursa.com/bourse/"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    articles = []
    for a in soup.select("a"):
        title = a.get_text(strip=True)
        link = a.get("href")

        if title and link and "bours" in title.lower():
            articles.append({
                "source": "ilboursa",
                "url": link,
                "title": title,
                "text": "",
                "published_at": datetime.utcnow().isoformat()
            })
    return articles
