from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Message(BaseModel):
    role: str
    content: str
    created_at: Optional[datetime] = None


class MessageInput(BaseModel):
    role: str
    content: str


class AddMessagesRequest(BaseModel):
    messages: List[MessageInput]


class SearchResult(BaseModel):
    message: str
    score: float
    created_at: datetime


class SearchResponse(BaseModel):
    results: List[SearchResult]
    total: int


class SummaryResponse(BaseModel):
    summary: str
    message_count: int


class Entity(BaseModel):
    name: str
    entity_type: str


class Fact(BaseModel):
    subject: str
    predicate: str
    object: str


class MessageResponse(BaseModel):
    messages: List[Message]
    total: int
