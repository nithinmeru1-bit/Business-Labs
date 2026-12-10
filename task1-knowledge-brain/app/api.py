from fastapi import Body, FastAPI, HTTPException

from .knowledge_service import get_knowledge_answer
from .models import QueryRequest, QueryResponse

app = FastAPI(title="Knowledge Brain API")


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "task1-knowledge-brain"}


@app.post("/query", response_model=QueryResponse)
def query(request: QueryRequest) -> QueryResponse:
    result = get_knowledge_answer(request.question)
    return QueryResponse(
        answer=result["answer"],
        status=result["status"],
        confidence=result["confidence"],
        sources=result["sources"],
        needs_human=result["needs_human"],
    )


@app.post("/knowledge")
def knowledge(payload: dict = Body(...)) -> dict:
    question = payload.get("question") if isinstance(payload, dict) else None
    if not isinstance(question, str) or not question.strip():
        raise HTTPException(status_code=400, detail="Question is required.")
    return get_knowledge_answer(question.strip())
