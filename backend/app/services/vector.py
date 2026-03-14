from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from typing import List, Dict, Any, Optional
import uuid


class QdrantService:
    def __init__(self, uri: str):
        self.client = QdrantClient(
            host=uri.split(":")[0], port=int(uri.split(":")[1]) if ":" in uri else 6333
        )
        self.collection_name = "opencontext_messages"

    def ensure_collection(self):
        try:
            self.client.get_collection(self.collection_name)
        except Exception:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=1536, distance=Distance.COSINE),
            )

    def add_message_vector(
        self, session_id: str, message_id: str, content: str, vector: List[float]
    ):
        self.ensure_collection()

        self.client.upsert(
            collection_name=self.collection_name,
            points=[
                PointStruct(
                    id=str(uuid.uuid4()),
                    vector=vector,
                    payload={
                        "session_id": session_id,
                        "message_id": message_id,
                        "content": content,
                    },
                )
            ],
        )

    def search(
        self, session_id: str, query_vector: List[float], limit: int = 10
    ) -> List[Dict[str, Any]]:
        try:
            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=query_vector,
                query_filter={
                    "must": [{"key": "session_id", "match": {"value": session_id}}]
                },
                limit=limit,
            )
            return [
                {
                    "message": r.payload.get("content", ""),
                    "score": r.score,
                    "message_id": r.payload.get("message_id"),
                }
                for r in results
            ]
        except Exception:
            return []

    def delete_session_vectors(self, session_id: str):
        try:
            self.client.delete(
                collection_name=self.collection_name,
                filter_selector={
                    "must": [{"key": "session_id", "match": {"value": session_id}}]
                },
            )
        except Exception:
            pass
