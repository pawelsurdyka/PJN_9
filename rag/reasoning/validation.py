def validate_answer(answer, retrieved_docs):
    if "BRAK DANYCH" in answer:
        return False

    # found_evidence = False
    # for doc in retrieved_docs:
    #     common_words = set(answer.lower().split()) & set(doc['text'].lower().split())
    #     if len(common_words) > 5:
    #         found_evidence = True
    #         break
    return True # found_evidence

def safe_mode_strategy(attempt=1):
    if attempt > 2:
        return "SAVE_TO_MEMORY"
    return "RETRY_WITH_NEW_PROMPT"
