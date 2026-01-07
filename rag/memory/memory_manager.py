import json
import os

MEMORY_FILE = os.path.join(os.path.dirname(__file__), "pending.json")


def save_to_memory(query, reason="low_confidence"):
    if os.path.exists(MEMORY_FILE):
        try:
            with open(MEMORY_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if not isinstance(data, dict) or "pending_queries" not in data:
                data = {"pending_queries": data if isinstance(data, list) else []}
        except json.JSONDecodeError:
            data = {"pending_queries": []}
    else:
        data = {"pending_queries": []}

    new_entry = {
        "id": len(data["pending_queries"]) + 1,
        "query": query,
        "status": "pending",
        "reason": reason
    }
    data["pending_queries"].append(new_entry)

    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def get_pending():
    if not os.path.exists(MEMORY_FILE): return []
    with open(MEMORY_FILE, "r") as f:
        return json.load(f)
