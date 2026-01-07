from rag_query import run_rag
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class QueryRequest(BaseModel):
    query: str


def get_answer(query: str) -> str:
    return run_rag(query)


@app.post("/api/ask")
def ask(request: QueryRequest):
    try:
        answer = run_rag(request.query)
        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}, 500

# uvicorn api:app --reload
