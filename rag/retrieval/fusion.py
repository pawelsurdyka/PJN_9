import re
from .elastic import search_es
from .qdrant import search_qdrant


def choose_weights(query):
    has_numbers = bool(re.search(r'\d+', query))
    has_acronyms = bool(re.search(r'\b[A-Z]{2,}\b', query))

    if has_numbers or has_acronyms:
        return {"es": 0.8, "qdrant": 0.2}  # Factual
    return {"es": 0.3, "qdrant": 0.7}  # Semantic


def hybrid_search(query, top_k=5):
    weights = choose_weights(query)
    es_results = search_es(query, size=top_k * 2)
    qd_results = search_qdrant(query, size=top_k * 2)

    combined = {}
    for rank, res in enumerate(es_results):
        combined[res['text']] = (1 / (1 + rank + 1)) * weights["es"]

    for rank, res in enumerate(qd_results):
        score = (1 / (1 + rank + 1)) * weights["qdrant"]
        combined[res['text']] = combined.get(res['text'], 0) + score

    sorted_res = sorted(combined.items(), key=lambda x: x[1], reverse=True)
    return [{"text": text, "score": score} for text, score in sorted_res[:top_k]]
