def filter_retrieved(docs, min_tokens=30, max_docs=5):
    filtered = [d for d in docs if len(d['text'].split()) >= min_tokens]

    stats = {
        "total": len(docs),
        "rejected": len(docs) - len(filtered),
        "final_count": len(filtered[:max_docs])
    }
    return filtered[:max_docs], stats
