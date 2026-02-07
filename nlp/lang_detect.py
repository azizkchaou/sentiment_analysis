import re

def detect_lang(text: str) -> str:
    if re.search(r"[\u0600-\u06FF]", text):
        return "ar"
    return "fr"
