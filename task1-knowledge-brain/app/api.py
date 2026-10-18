from fastapi import FastAPI
from pydantic import BaseModel

from .models import QueryRequest, QueryResponse
from .knowledge_service import get_knowledge_answer

app = FastAPI(title="Knowledge Brain API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest) -> QueryResponse:
    result = get_knowledge_answer(request.question)
    return QueryResponse(
        answer=result["answer"],
        status=result["status"],
        confidence=result["confidence"],
        sources=[
            {
                "title": source["title"],
                "url": source["url"],
                "relevance": source["relevance"],
            }
            for source in result["sources"]
        ],
        needs_human=result["needs_human"],
    )
