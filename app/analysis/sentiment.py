from transformers import pipeline
_sentiment_pipe = None
def get_sentiment_model():
    global _sentiment_pipe
    if _sentiment_pipe is None: _sentiment_pipe = pipeline("text-classification", model="ProsusAI/finbert", truncation=True, max_length=512)
    return _sentiment_pipe
def score_headlines(headlines):
    model = get_sentiment_model()
    scores = [model(h)[0]["score"] if model(h)[0]["label"]=="positive" else -model(h)[0]["score"] for h in headlines]
    return {"aggregate_sentiment": sum(scores)/len(scores) if scores else 0.0}
