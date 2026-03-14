from fastapi import APIRouter, Depends, HTTPException, Request
from app.models.schemas import (
    AddMessagesRequest,
    MessageResponse,
    SearchResponse,
    SearchResult,
    SummaryResponse,
    Entity,
    Fact,
)
from typing import List
from datetime import datetime
import os

router = APIRouter()


def get_optional_api_key(x_api_key: str = None):
    return x_api_key


@router.post("/{session_id}/messages", response_model=MessageResponse)
async def add_messages(
    session_id: str,
    request: AddMessagesRequest,
    req: Request,
    api_key: str = Depends(get_optional_api_key),
):
    messages = []

    if req.app.state.neo4j:
        for msg in request.messages:
            await req.app.state.neo4j.add_message(
                session_id=session_id, role=msg.role, content=msg.content
            )
            messages.append(
                {
                    "role": msg.role,
                    "content": msg.content,
                    "created_at": datetime.utcnow(),
                }
            )

    return MessageResponse(messages=messages, total=len(messages))


@router.get("/{session_id}/messages", response_model=MessageResponse)
async def get_messages(
    session_id: str,
    limit: int = 100,
    req: Request = None,
    api_key: str = Depends(get_optional_api_key),
):
    messages = []

    if req.app.state.neo4j:
        messages = await req.app.state.neo4j.get_messages(session_id, limit)

    return MessageResponse(messages=messages, total=len(messages))


@router.delete("/{session_id}")
async def delete_session(
    session_id: str, req: Request = None, api_key: str = Depends(get_optional_api_key)
):
    if req.app.state.neo4j:
        await req.app.state.neo4j.delete_session(session_id)

    if req.app.state.qdrant:
        req.app.state.qdrant.delete_session_vectors(session_id)

    return {"status": "deleted", "session_id": session_id}


@router.get("/{session_id}/search", response_model=SearchResponse)
async def search_memory(
    session_id: str,
    query: str,
    limit: int = 10,
    req: Request = None,
    api_key: str = Depends(get_optional_api_key),
):
    # For demo purposes, return empty results if Qdrant not configured
    # In production, would embed the query and search vectors
    results = []

    if req.app.state.qdrant:
        # Placeholder: would use actual embedding model
        # query_vector = embed(query)
        # results = req.app.state.qdrant.search(session_id, query_vector, limit)
        pass

    return SearchResponse(results=results, total=len(results))


@router.get("/{session_id}/summary", response_model=SummaryResponse)
async def get_summary(
    session_id: str, req: Request = None, api_key: str = Depends(get_optional_api_key)
):
    messages = []
    if req.app.state.neo4j:
        messages = await req.app.state.neo4j.get_messages(session_id, 50)

    summary = f"Session contains {len(messages)} messages."

    return SummaryResponse(summary=summary, message_count=len(messages))


@router.get("/{session_id}/entities", response_model=List[Entity])
async def get_entities(
    session_id: str, req: Request = None, api_key: str = Depends(get_optional_api_key)
):
    entities = []

    if req.app.state.neo4j:
        entities = await req.app.state.neo4j.get_entities(session_id)

    return [Entity(name=e["name"], entity_type=e["entity_type"]) for e in entities]


@router.get("/{session_id}/facts", response_model=List[Fact])
async def get_facts(
    session_id: str, req: Request = None, api_key: str = Depends(get_optional_api_key)
):
    facts = []

    if req.app.state.neo4j:
        facts = await req.app.state.neo4j.get_facts(session_id)

    return [
        Fact(subject=f["subject"], predicate=f["predicate"], object=f["object"])
        for f in facts
    ]
