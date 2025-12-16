from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def tfidf_similarity(text_a: str, text_b: str) -> float:
    vectorizer = TfidfVectorizer(stop_words="english")
    X = vectorizer.fit_transform([text_a, text_b])
    score = cosine_similarity(X[0], X[1])[0][0]
    return float(score)