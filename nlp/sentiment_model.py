from transformers import pipeline

_classifier = pipeline(
    "text-classification",
    model="lxyuan/distilbert-base-multilingual-cased-sentiments-student"
)

def predict_sentiment(title: str, text: str):
    content = (title + " " + text)[:512]
    result = _classifier(content)[0]
    return result["label"].lower(), float(result["score"])
