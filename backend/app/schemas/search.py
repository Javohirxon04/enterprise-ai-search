from pydantic import BaseModel


class SearchRequest(BaseModel):
    query: str
    limit: int = 5
    conversation_id: str | None = None


class SearchResponse(BaseModel):
    content: str
    score: float
    metadata: dict