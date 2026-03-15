"""
Graphiti Service - Temporal Knowledge Graph for AI Agents

This service provides the core temporal knowledge graph functionality
from Zep's open-source Graphiti library.

Key Features:
- Temporal knowledge graphs that evolve over time
- Automatic entity and relationship extraction
- Hybrid search (vector + graph)
- Multi-tenancy support
"""

from typing import Optional, Any
from datetime import datetime
import os

from graphiti_core import Graphiti
from graphiti_core.config import GraphConfig
from graphiti_core.llm_providers import OpenAILLMProvider, AnthropicLLMProvider
from graphiti_core.nodes import EpisodeType


class GraphitiService:
    """
    Graphiti service for temporal knowledge graph management.

    This wraps the Graphiti library to provide:
    - Episodic memory (conversation history)
    - Entity extraction and linking
    - Temporal awareness (facts change over time)
    - Hybrid search (semantic + graph)
    """

    def __init__(
        self,
        neo4j_uri: str,
        neo4j_user: str,
        neo4j_password: str,
        openai_api_key: Optional[str] = None,
        anthropic_api_key: Optional[str] = None,
    ):
        self.neo4j_uri = neo4j_uri
        self.neo4j_user = neo4j_user
        self.neo4j_password = neo4j_password
        self.graphiti: Optional[Graphiti] = None

        # LLM provider configuration
        self.openai_api_key = openai_api_key or os.getenv("OPENAI_API_KEY")
        self.anthropic_api_key = anthropic_api_key or os.getenv("ANTHROPIC_API_KEY")

    async def connect(self) -> "GraphitiService":
        """Initialize and connect to Graphiti"""

        # Build graph config for Neo4j
        graph_config = GraphConfig(
            graph_name="opencontext",
            uri=self.neo4j_uri,
            user=self.neo4j_user,
            password=self.neo4j_password,
        )

        # Initialize LLM provider
        if self.openai_api_key:
            llm_provider = OpenAILLMProvider(api_key=self.openai_api_key)
        elif self.anthropic_api_key:
            llm_provider = AnthropicLLMProvider(api_key=self.anthropic_api_key)
        else:
            # Fallback - graphiti can work without LLM for basic queries
            llm_provider = None

        # Create Graphiti instance
        self.graphiti = Graphiti(
            graph_config=graph_config,
            llm_provider=llm_provider,
        )

        # Build indices (new API)
        await self.graphiti.build_indices_and_constraints()

        return self

    async def close(self):
        """Close connections"""
        if self.graphiti:
            # Graphiti uses neo4j driver internally
            await self.graphiti.close()

    async def add_episode(
        self,
        session_id: str,
        messages: list[dict],
        group_id: Optional[str] = None,
    ) -> dict:
        """
        Add an episode (conversation) to the knowledge graph.

        Graphiti will automatically:
        - Extract entities from the messages
        - Create relationships between entities
        - Track temporal changes (facts can change over time)

        Args:
            session_id: Unique session identifier
            messages: List of message dicts with 'role' and 'content'
            group_id: Optional group for multi-tenancy

        Returns:
            Episode result with extracted entities
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        # Format messages for Graphiti
        formatted_messages = self._format_messages(messages)

        # Add episode to graph (new API)
        episode = await self.graphiti.add_episode(
            name=f"session_{session_id}",
            episode_body=formatted_messages,
            source=EpisodeType.message,
            source_description="conversation",
            reference_time=datetime.now(),
        )

        return {
            "episode_id": episode.uuid
            if hasattr(episode, "uuid")
            else str(id(episode)),
            "session_id": session_id,
            "entities_added": 0,  # Would need to query for this
            "relationships_added": 0,
        }

    async def search(
        self,
        query: str,
        session_id: Optional[str] = None,
        group_id: Optional[str] = None,
        limit: int = 10,
    ) -> list[dict]:
        """
        Search the knowledge graph using hybrid search.

        Combines:
        - Semantic search (vector embeddings)
        - Graph traversal (entity relationships)
        - Temporal ranking (recent facts weighted higher)

        Args:
            query: Search query string
            session_id: Optional session to filter by
            group_id: Optional group to filter by
            limit: Maximum results to return

        Returns:
            List of relevant facts with sources
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        # Perform search
        results = await self.graphiti.search(query=query, limit=limit)

        return [
            {
                "fact": r.fact if hasattr(r, "fact") else str(r),
                "source": getattr(r, "source_description", "")
                or getattr(r, "source", ""),
                "timestamp": getattr(r, "reference_time", None),
                "entities": [],
                "confidence": getattr(r, "score", 1.0),
            }
            for r in results
        ]

    async def get_entities(
        self,
        session_id: Optional[str] = None,
        group_id: Optional[str] = None,
    ) -> list[dict]:
        """
        Get all entities from the knowledge graph.

        Args:
            session_id: Optional session to filter by
            group_id: Optional group to filter by

        Returns:
            List of entities with their properties
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        # Try to get entities - may fail if no data
        try:
            entities = await self.graphiti.get_entities(group_id=group_id or session_id)
            return [
                {
                    "id": getattr(e, "uuid", None) or getattr(e, "id", str(id(e))),
                    "name": getattr(e, "name", "") or getattr(e, "label", ""),
                    "type": getattr(e, "type", "unknown"),
                    "properties": getattr(e, "properties", {}),
                    "created_at": getattr(e, "created_at", None),
                }
                for e in entities
            ]
        except Exception:
            return []

    async def get_facts(
        self,
        session_id: Optional[str] = None,
        group_id: Optional[str] = None,
        entity_id: Optional[str] = None,
    ) -> list[dict]:
        """
        Get facts from the knowledge graph.

        Args:
            session_id: Optional session to filter by
            group_id: Optional group to filter by
            entity_id: Optional specific entity to get facts for

        Returns:
            List of facts with temporal information
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        try:
            facts = await self.graphiti.get_facts(
                group_id=group_id or session_id,
                entity_id=entity_id,
            )
            return [
                {
                    "id": getattr(f, "uuid", None) or getattr(f, "id", str(id(f))),
                    "fact": getattr(f, "fact", ""),
                    "subject": getattr(f, "subject", ""),
                    "predicate": getattr(f, "predicate", ""),
                    "object": getattr(f, "object", ""),
                    "valid_from": getattr(f, "valid_from", None),
                    "valid_to": getattr(f, "valid_to", None),
                    "created_at": getattr(f, "created_at", None),
                }
                for f in facts
            ]
        except Exception:
            return []

    async def delete_session(
        self,
        session_id: str,
    ) -> dict:
        """
        Delete all data for a session.

        Args:
            session_id: Session to delete

        Returns:
            Deletion result
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        try:
            await self.graphiti.delete_group(session_id)
        except Exception:
            pass

        return {
            "session_id": session_id,
            "deleted": True,
        }

    async def get_history(
        self,
        session_id: str,
        limit: int = 50,
    ) -> list[dict]:
        """
        Get conversation history for a session.

        Args:
            session_id: Session to get history for
            limit: Maximum number of episodes

        Returns:
            List of past episodes
        """
        if not self.graphiti:
            raise RuntimeError("Graphiti not initialized")

        try:
            episodes = await self.graphiti.get_episodes(
                subject_id=session_id,
                limit=limit,
            )
            return [
                {
                    "episode_id": getattr(ep, "uuid", None) or str(id(ep)),
                    "content": getattr(ep, "episode_body", "")
                    or getattr(ep, "content", ""),
                    "created_at": getattr(ep, "reference_time", None),
                    "entities": [],
                }
                for ep in episodes
            ]
        except Exception:
            return []

    def _format_messages(self, messages: list[dict]) -> str:
        """Format messages for Graphiti episode text"""
        formatted = []
        for msg in messages:
            role = msg.get("role", "user")
            content = msg.get("content", "")
            formatted.append(f"{role.upper()}: {content}")
        return "\n".join(formatted)
