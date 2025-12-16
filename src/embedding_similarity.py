from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

_model = SentenceTransformer("all-MiniLM-L6-v2")

def embedding_similarity(text_a: str, text_b: str) -> float:
    emb = _model.encode([text_a, text_b])
    score = cosine_similarity([emb[0]], [emb[1]])[0][0]
    return float(score)
