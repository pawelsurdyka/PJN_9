# Intelligent RAG System – Laboratory 9

**Course:** Przetwarzanie języka naturalnego

**Laboratory:** 9, Intelligent RAG: reasoning, memory, verification

**Author:** *Paweł Surdyka*

---

## Cel projektu

Celem laboratorium było zaprojektowanie i zaimplementowanie **inteligentnego systemu RAG (Retrieval-Augmented Generation)**, który integruje:

* hybrydowe wyszukiwanie (symboliczne + semantyczne),
* adaptacyjne ważenie źródeł,
* dekompozycję zapytań,
* pamięć nierozwiązanych pytań,
* warstwę weryfikacji odpowiedzi (anti-hallucination),
* modularną architekturę umożliwiającą dalszą rozbudowę.

System stanowi **zalążek agenta AI**, zdolnego do podejmowania decyzji, kiedy odpowiedź jest niewystarczająco wiarygodna.

---

## Architektura systemu

Pipeline RAG oparty jest na schemacie:

```
User Query
   ↓
Query Analysis & Decomposition
   ↓
Adaptive Hybrid Retrieval
(Qdrant + ElasticSearch)
   ↓
Fusion (Reciprocal Rank Fusion)
   ↓
Chunking & Filtering
   ↓
RAG Prompt Construction
   ↓
LLM (Ollama)
   ↓
Answer Validation
   ↓
Final Answer / Memory
```

---

## 📂 Struktura repozytorium

```
rag/
├── retrieval/
│   ├── elastic.py       # wyszukiwanie symboliczne (ElasticSearch)
│   ├── qdrant.py        # wyszukiwanie semantyczne (Qdrant)
│   └── fusion.py        # RRF + adaptacyjne wagi
│
├── reasoning/
│   ├── chunking.py      # filtrowanie i selekcja dokumentów
│   ├── prompt.py        # decomposition, clarification, prompt RAG
│   └── validation.py   # walidacja odpowiedzi (anti-hallucination)
│
├── memory/
│   └── pending.json    # pamięć nierozwiązanych zapytań
│
└── rag_query.py         # główny orchestrator RAG
```

Każdy moduł odpowiada jednemu logicznemu etapowi systemu RAG.

---

## Wymagania systemowe

### Usługi

* **ElasticSearch** (port `9200`)
* **Qdrant** (port `6333`)
* **Ollama** (port `11434`)

### Biblioteki Python

```txt
requests
sentence-transformers
numpy
tqdm
pandas
```

Model embeddingów:

```
intfloat/multilingual-e5-small
```

Model LLM (Ollama):

```
gemma2:2b
```

---

## 🔍 Kluczowe funkcjonalności

### Adaptacyjny retrieval

System analizuje zapytanie i dynamicznie zmienia wagi:

* zapytania faktograficzne → większa waga ElasticSearch,
* zapytania semantyczne → większa waga Qdrant.

### Query Decomposition

Złożone pytania są dzielone na:

* pytanie główne,
* podzapytania pomocnicze.

### Clarification Questions

Dla zapytań niejednoznacznych system generuje pytania doprecyzowujące z użyciem LLM.

### Chunking i filtrowanie

Odrzucane są:

* dokumenty zbyt krótkie,
* dokumenty nietrafne.

Zbierane są statystyki odrzuceń.

### Memory – pytania nierozwiązane

Jeżeli:

* retrieval nie zwróci danych,
* odpowiedź nie przejdzie walidacji,

zapytanie trafia do pamięci `pending.json`.

### Warstwa weryfikacji (SAFE MODE)

System sprawdza, czy odpowiedź:

* rzeczywiście opiera się na zwróconych dokumentach,
* nie zawiera halucynacji.

W trybie SAFE MODE odpowiedź może zostać odrzucona.

---

## Uruchomienie

Przykładowe użycie w Pythonie:

```python
from rag_query import rag_answer

response = rag_answer(
    query="Jakie dane o klimacie po 2020 roku w Polsce?",
    safe_mode=True
)

print(response)
```

---

## Testowanie i benchmark

System był testowany na:

* zapytaniach semantycznych (Lab 6),
* zapytaniach hybrydowych (Lab 7),
* zapytaniach zdekomponowanych (Lab 9),
* zapytaniach błędnych,
* zapytaniach spoza korpusu.

Jakość oceniana była wg kryteriów:

* poprawność merytoryczna,
* obecność cytatów,
* brak halucynacji,
* skuteczność retrievalu.

---
