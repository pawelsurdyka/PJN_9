import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
OLLAMA_MODEL = "gemma2:2b"


def call_llm(prompt, format_json=False):
    payload = {
        "model": OLLAMA_MODEL,
        "prompt": prompt,
        "stream": False
    }
    if format_json: payload["format"] = "json"

    res = requests.post(OLLAMA_URL, json=payload)
    return res.json().get("response")


def decompose_query(user_input):
    prompt = f"""Zdekomponuj pytanie na pytanie główne i 2 podpytania pomocnicze w formacie JSON:
    Pytanie: {user_input}
    Format: {{"main_question": "...", "sub_questions": ["...", "..."]}}"""

    response = call_llm(prompt, format_json=True)
    return json.loads(response)


def generate_clarification(user_input):
    prompt = f"Zapytanie użytkownika jest niejasne: '{user_input}'. Zaproponuj 2 krótkie pytania doprecyzowujące."
    return call_llm(prompt)


def get_rag_prompt(context, question):
    return f"""Odpowiedz WYŁĄCZNIE na podstawie fragmentów. Używaj cytatów z fragmentów przy udzielaniu odpowiedzi.
    Jeżeli odpowiedź nie wynika jednoznacznie z fragmentów, napisz 'BRAK DANYCH'. 
    Fragmenty: {context}
    Pytanie: {question}"""
