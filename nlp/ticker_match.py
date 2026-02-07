def extract_tickers(title: str, text: str, tickers_dict: dict):
    content = (title + " " + text).lower()
    found = []

    for ticker, aliases in tickers_dict.items():
        for a in aliases:
            if a.lower() in content:
                found.append(ticker)
                break

    return list(set(found))
