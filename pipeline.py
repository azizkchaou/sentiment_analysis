import yaml
import json
from collections import defaultdict

from scrappers.ilboursa import fetch_ilboursa_articles
from scrappers.tustex import fetch_tustex_articles
from scrappers.bvmt import fetch_bvmt_articles

from nlp.lang_detect import detect_lang
from nlp.sentiment_model import predict_sentiment
from nlp.ticker_match import extract_tickers


def signed_score(label, score):
    if label == "positive":
        return score
    if label == "negative":
        return -score
    return 0.0


def run():
    with open("config.yaml", "r") as f:
        tickers_dict = yaml.safe_load(f)["tickers"]

    articles = []
    articles += fetch_ilboursa_articles()
    articles += fetch_tustex_articles()
    articles += fetch_bvmt_articles()

    agg = defaultdict(lambda: {
        "sum": 0.0,
        "count": 0,
        "counts": {"positive": 0, "neutral": 0, "negative": 0},
        "articles": [],
        "sources": set()
    })

    for a in articles:
        lang = detect_lang(a["title"])
        if lang not in ("fr", "ar"):
            continue

        tickers = extract_tickers(a["title"], a["text"], tickers_dict)
        if not tickers:
            continue

        label, score = predict_sentiment(a["title"], a["text"])
        day = a["published_at"][:10]

        for t in tickers:
            key = (t, day)
            agg[key]["sum"] += signed_score(label, score)
            agg[key]["count"] += 1
            agg[key]["counts"][label] += 1
            agg[key]["sources"].add(a["source"])
            agg[key]["articles"].append({
                "title": a["title"],
                "source": a["source"],
                "url": a["url"],
                "label": label,
                "score": score
            })

    with open("output/daily_sentiment.jsonl", "w", encoding="utf-8") as f:
        for (ticker, day), v in agg.items():
            mean = v["sum"] / max(v["count"], 1)
            final_label = "positive" if mean > 0.05 else "negative" if mean < -0.05 else "neutral"

            f.write(json.dumps({
                "ticker": ticker,
                "date": day,
                "sentiment_score": round(mean, 4),
                "label": final_label,
                "counts": v["counts"],
                "sources": list(v["sources"]),
                "articles": v["articles"][:5],
                "method": "mean_signed_score"
            }, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    run()
