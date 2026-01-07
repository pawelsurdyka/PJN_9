import requests
from sentence_transformers import SentenceTransformer

MODEL_NAME = "intfloat/multilingual-e5-small"
embedder = SentenceTransformer(MODEL_NAME)
QDRANT_URL = "http://localhost:6333"
QDRANT_COLLECTION = "culturax_qd"

def search_qdrant(query, size=5):
    vector = embedder.encode(query).tolist()
    payload = {
        "vector": vector,
        "limit": size,
        "with_payload": True
    }
    response = requests.post(f"{QDRANT_URL}/collections/{QDRANT_COLLECTION}/points/search", json=payload)
    results = response.json().get('result', [])
    return [{"text": r['payload']['text'], "score": r['score'], "id": r['id'], "source": "qdrant"} for r in results]
