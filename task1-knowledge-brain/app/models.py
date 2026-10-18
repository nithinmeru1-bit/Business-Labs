from pydantic import BaseModel, Field
from typing import List, Optional


class SourceRecord(BaseModel):
    title: str
    url: str
    relevance: float = Field(default=0.0)


class QueryRequest(BaseModel):
    question: str
    context: Optional[str] = None


class QueryResponse(BaseModel):
    answer: str
    status: str = "answered"
    confidence: float = 0.0
    sources: List[SourceRecord] = []
    needs_human: bool = False
