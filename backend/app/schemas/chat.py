from typing import List

from pydantic import BaseModel


class ChatRequest(BaseModel):
    conversation_id: str
    question: str


class Source(BaseModel):
    file_name: str
    chunk_id: int
    score: float


class ChatResponse(BaseModel):
    answer: str
    sources: List[Source]