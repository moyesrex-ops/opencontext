"""Memory API client for OpenContext."""

from typing import List, Dict, Any, Optional
import httpx


class MemoryClient:
    """Client for memory-related API operations."""

    def __init__(self, client: httpx.Client):
        self._client = client

    def add_messages(
        self, session_id: str, messages: List[Dict[str, str]]
    ) -> Dict[str, Any]:
        """
        Add messages to a session's memory.

        Args:
            session_id: Unique identifier for the session
            messages: List of message dicts with 'role' and 'content' keys

        Returns:
            Response with message count
        """
        response = self._client.post(
            f"/api/v1/memory/{session_id}/messages", json={"messages": messages}
        )
        response.raise_for_status()
        return response.json()

    def get_messages(self, session_id: str, limit: int = 100) -> List[Dict[str, Any]]:
        """
        Get messages from a session.

        Args:
            session_id: Unique identifier for the session
            limit: Maximum number of messages to retrieve

        Returns:
            List of messages
        """
        response = self._client.get(
            f"/api/v1/memory/{session_id}/messages", params={"limit": limit}
        )
        response.raise_for_status()
        data = response.json()
        return data.get("messages", [])

    def delete_session(self, session_id: str) -> Dict[str, str]:
        """
        Delete a session and all its messages.

        Args:
            session_id: Unique identifier for the session

        Returns:
            Deletion status
        """
        response = self._client.delete(f"/api/v1/memory/{session_id}")
        response.raise_for_status()
        return response.json()

    def search(self, session_id: str, query: str, limit: int = 10) -> Dict[str, Any]:
        """
        Search messages in a session.

        Args:
            session_id: Unique identifier for the session
            query: Search query
            limit: Maximum number of results

        Returns:
            Search results
        """
        response = self._client.get(
            f"/api/v1/memory/{session_id}/search",
            params={"query": query, "limit": limit},
        )
        response.raise_for_status()
        return response.json()

    def get_summary(self, session_id: str) -> Dict[str, Any]:
        """
        Get a summary of a session.

        Args:
            session_id: Unique identifier for the session

        Returns:
            Summary information
        """
        response = self._client.get(f"/api/v1/memory/{session_id}/summary")
        response.raise_for_status()
        return response.json()

    def get_entities(self, session_id: str) -> List[Dict[str, str]]:
        """
        Get extracted entities from a session.

        Args:
            session_id: Unique identifier for the session

        Returns:
            List of entities
        """
        response = self._client.get(f"/api/v1/memory/{session_id}/entities")
        response.raise_for_status()
        return response.json()

    def get_facts(self, session_id: str) -> List[Dict[str, str]]:
        """
        Get extracted facts from a session.

        Args:
            session_id: Unique identifier for the session

        Returns:
            List of facts
        """
        response = self._client.get(f"/api/v1/memory/{session_id}/facts")
        response.raise_for_status()
        return response.json()
