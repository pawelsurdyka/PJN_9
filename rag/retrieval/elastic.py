import requests
import json

ES_URL = "http://localhost:9200"
ES_INDEX = "culturax_es"
HEADERS = {"Content-Type": "application/json"}


def search_es(query, size=5):
    payload = {
        "query": {
            "match": {"text": query}
        },
        "size": size
    }
    response = requests.post(f"{ES_URL}/{ES_INDEX}/_search", headers=HEADERS, data=json.dumps(payload))
    hits = response.json().get('hits', {}).get('hits', [])
    return [{"text": h['_source']['text'], "score": h['_score'], "id": h['_id'], "source": "elastic"} for h in hits]
