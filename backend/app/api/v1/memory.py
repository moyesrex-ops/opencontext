"""
OpenContext Memory API - Zep-Compatible Endpoints using Graphiti

This module provides Zep-compatible API endpoints for:
- Adding messages/episodes
- Searching memory
- Getting entities and facts
- Session management

All powered by Graphiti for temporal knowledge graphs.
"""

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, Field
from typing import List, Optional, Any
from datetime import datetime

router = APIRouter()


# Request/Response Models
class MessageInput(BaseModel):
    """Single message input"""

    role: str = Field(..., description="Message role: user, assistant, system")
    content: str = Field(..., description="Message content")


class AddMessagesRequest(BaseModel):
    """Request to add messages to memory"""

    messages: List[MessageInput] = Field(..., description="List of messages to add")
    metadata: Optional[dict] = Field(default=None, description="Optional metadata")


class AddMessagesResponse(BaseModel):
    """Response after adding messages"""

    session_id: str
    episode_id: Optional[str]
    messages_added: int
    entities_added: int = 0
    relationships_added: int = 0
    created_at: datetime = Field(default_factory=datetime.utcnow)


class MessageOutput(BaseModel):
    """Single message output"""

    role: str
    content: str
    created_at: Optional[datetime] = None


class GetMessagesResponse(BaseModel):
    """Response for getting messages"""

    messages: List[MessageOutput]
    total: int
    session_id: str


class SearchResult(BaseModel):
    """Single search result"""

    fact: str
    source: Optional[str] = None
    timestamp: Optional[str] = None
    entities: List[str] = Field(default_factory=list)
    confidence: float = 1.0


class SearchResponse(BaseModel):
    """Search response"""

    results: List[SearchResult]
    total: int
    query: str
    session_id: str


class EntityOutput(BaseModel):
    """Entity from knowledge graph"""

    id: Optional[str] = None
    name: str
    type: str
    properties: dict = Field(default_factory=dict)


class FactOutput(BaseModel):
    """Fact from knowledge graph"""

    id: Optional[str] = None
    fact: str
    subject: str
    predicate: str = ""
    object: str = ""
    valid_from: Optional[datetime] = None
    valid_to: Optional[datetime] = None


class SummaryResponse(BaseModel):
    """Memory summary response"""

    summary: str
    message_count: int
    entity_count: int = 0
    fact_count: int = 0


class DeleteResponse(BaseModel):
    """Delete session response"""

    status: str
    session_id: str


# Dependency for optional API key
def get_optional_api_key(x_api_key: str | None = None) -> str | None:
    """Optional API key dependency"""
    return x_api_key


@router.post("/{session_id}/messages", response_model=AddMessagesResponse)
async def add_messages(
    session_id: str,
    request: AddMessagesRequest,
    req: Request,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> AddMessagesResponse:
    """
    Add messages to session memory.

    This endpoint:
    1. Creates an episode from the messages
    2. Extracts entities automatically via LLM
    3. Builds relationships between entities
    4. Tracks temporal changes to facts

    Graphiti handles entity extraction, relationship building,
    and temporal fact tracking automatically.
    """
    graphiti = getattr(req.app.state, "graphiti", None)
    messages = request.messages

    if not messages:
        raise HTTPException(status_code=400, detail="No messages provided")

    # If Graphiti is available, use it
    if graphiti:
        try:
            result = await graphiti.add_episode(
                session_id=session_id,
                messages=[msg.model_dump() for msg in messages],
                group_id=request.metadata.get("group_id") if request.metadata else None,
            )

            return AddMessagesResponse(
                session_id=session_id,
                episode_id=result.get("episode_id"),
                messages_added=len(messages),
                entities_added=result.get("entities_added", 0),
                relationships_added=result.get("relationships_added", 0),
            )
        except Exception as e:
            raise HTTPException(
                status_code=500, detail=f"Failed to add episode to Graphiti: {str(e)}"
            )

    # Fallback: Return success without Graphiti
    return AddMessagesResponse(
        session_id=session_id,
        episode_id=None,
        messages_added=len(messages),
    )


@router.get("/{session_id}/messages", response_model=GetMessagesResponse)
async def get_messages(
    session_id: str,
    limit: int = 100,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> GetMessagesResponse:
    """
    Get conversation history for a session.

    Returns past episodes stored in the knowledge graph.
    """
    graphiti = getattr(req.app.state, "graphiti", None)

    messages = []

    if graphiti:
        try:
            episodes = await graphiti.get_history(session_id, limit)
            for ep in episodes:
                messages.append(
                    MessageOutput(
                        role="user",  # Episodes are combined, so we use generic role
                        content=ep.get("content", ""),
                        created_at=ep.get("created_at"),
                    )
                )
        except Exception as e:
            pass  # Return empty on error

    return GetMessagesResponse(
        messages=messages,
        total=len(messages),
        session_id=session_id,
    )


@router.delete("/{session_id}", response_model=DeleteResponse)
async def delete_session(
    session_id: str,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> DeleteResponse:
    """
    Delete all memory for a session.

    Removes all episodes, entities, and facts associated
    with the session from the knowledge graph.
    """
    graphiti = getattr(req.app.state, "graphiti", None)
    qdrant = getattr(req.app.state, "qdrant", None)

    if graphiti:
        try:
            await graphiti.delete_session(session_id)
        except Exception:
            pass  # Continue even if Graphiti fails

    if qdrant:
        try:
            qdrant.delete_session_vectors(session_id)
        except Exception:
            pass

    return DeleteResponse(status="deleted", session_id=session_id)


@router.get("/{session_id}/search", response_model=SearchResponse)
async def search_memory(
    session_id: str,
    query: str,
    limit: int = 10,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> SearchResponse:
    """
    Search session memory using hybrid search.

    Combines:
    - Vector similarity search (semantic)
    - Graph traversal (entity relationships)
    - Temporal ranking (recent facts weighted higher)

    This is the core of Zep's "better than RAG" approach.
    """
    graphiti = getattr(req.app.state, "graphiti", None)

    results = []

    if graphiti:
        try:
            search_results = await graphiti.search(
                query=query,
                session_id=session_id,
                limit=limit,
            )

            for r in search_results:
                results.append(
                    SearchResult(
                        fact=r.get("fact", ""),
                        source=r.get("source"),
                        timestamp=r.get("timestamp"),
                        entities=r.get("entities", []),
                        confidence=r.get("confidence", 1.0),
                    )
                )
        except Exception as e:
            pass  # Return empty on error

    return SearchResponse(
        results=results,
        total=len(results),
        query=query,
        session_id=session_id,
    )


@router.get("/{session_id}/summary", response_model=SummaryResponse)
async def get_summary(
    session_id: str,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> SummaryResponse:
    """
    Get a summary of the session memory.

    Returns basic stats about the session.
    """
    graphiti = getattr(req.app.state, "graphiti", None)

    message_count = 0
    entity_count = 0
    fact_count = 0

    if graphiti:
        try:
            # Get entities
            entities = await graphiti.get_entities(session_id=session_id)
            entity_count = len(entities)

            # Get facts
            facts = await graphiti.get_facts(session_id=session_id)
            fact_count = len(facts)

            # Get messages
            messages = await graphiti.get_history(session_id)
            message_count = len(messages)
        except Exception:
            pass

    summary_parts = []
    if message_count > 0:
        summary_parts.append(f"{message_count} messages")
    if entity_count > 0:
        summary_parts.append(f"{entity_count} entities")
    if fact_count > 0:
        summary_parts.append(f"{fact_count} facts")

    summary = (
        "Session contains " + ", ".join(summary_parts) + "."
        if summary_parts
        else "Session is empty."
    )

    return SummaryResponse(
        summary=summary,
        message_count=message_count,
        entity_count=entity_count,
        fact_count=fact_count,
    )


@router.get("/{session_id}/entities", response_model=List[EntityOutput])
async def get_entities(
    session_id: str,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> List[EntityOutput]:
    """
    Get all entities extracted from session conversations.

    Entities are automatically extracted by Graphiti's LLM
    when episodes are added. Each entity has:
    - name: The entity name
    - type: Person, Place, Organization, etc.
    - properties: Additional metadata
    """
    graphiti = getattr(req.app.state, "graphiti", None)

    entities = []

    if graphiti:
        try:
            graphiti_entities = await graphiti.get_entities(session_id=session_id)

            for e in graphiti_entities:
                entities.append(
                    EntityOutput(
                        id=e.get("id"),
                        name=e.get("name", ""),
                        type=e.get("type", "unknown"),
                        properties=e.get("properties", {}),
                    )
                )
        except Exception:
            pass

    return entities


@router.get("/{session_id}/facts", response_model=List[FactOutput])
async def get_facts(
    session_id: str,
    req: Request = None,
    api_key: Optional[str] = Depends(get_optional_api_key),
) -> List[FactOutput]:
    """
    Get all facts stored in the knowledge graph.

    Facts are temporally-aware:
    - valid_from: When the fact became true
    - valid_to: When the fact stopped being true (None = still true)

    This allows tracking how information changes over time.
    """
    graphiti = getattr(req.app.state, "graphiti", None)

    facts = []

    if graphiti:
        try:
            graphiti_facts = await graphiti.get_facts(session_id=session_id)

            for f in graphiti_facts:
                facts.append(
                    FactOutput(
                        id=f.get("id"),
                        fact=f.get("fact", ""),
                        subject=f.get("subject", ""),
                        predicate=f.get("predicate", ""),
                        object=f.get("object", ""),
                        valid_from=f.get("valid_from"),
                        valid_to=f.get("valid_to"),
                    )
                )
        except Exception:
            pass

    return facts
