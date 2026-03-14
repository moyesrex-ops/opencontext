"""OpenContext client for interacting with the API."""

from typing import Optional, List, Dict, Any
import httpx

from .memory import MemoryClient


class OpenContext:
    """Main client for OpenContext API."""

    def __init__(
        self,
        base_url: str = "http://localhost:8000",
        api_key: Optional[str] = None,
        timeout: float = 30.0,
    ):
        """
        Initialize the OpenContext client.

        Args:
            base_url: Base URL of the OpenContext API
            api_key: API key for authentication
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key
        self.timeout = timeout

        headers = {}
        if api_key:
            headers["X-API-Key"] = api_key

        self._client = httpx.Client(
            base_url=self.base_url, headers=headers, timeout=timeout
        )

        self.memory = MemoryClient(self._client)

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._client.close()

    def close(self):
        """Close the HTTP client."""
        self._client.close()

    @property
    def health(self) -> Dict[str, Any]:
        """Check API health status."""
        response = self._client.get("/api/v1/health")
        response.raise_for_status()
        return response.json()
