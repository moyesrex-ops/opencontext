from neo4j import AsyncGraphDatabase
from typing import Optional, List, Dict, Any
import json


class Neo4jService:
    def __init__(self, uri: str, user: str, password: str):
        self.uri = uri
        self.user = user
        self.password = password
        self.driver = None

    async def connect(self):
        self.driver = AsyncGraphDatabase.driver(
            self.uri, auth=(self.user, self.password)
        )

    async def close(self):
        if self.driver:
            await self.driver.close()

    async def add_message(self, session_id: str, role: str, content: str):
        if not self.driver:
            return

        async with self.driver.session() as session:
            await session.run(
                """
                MERGE (s:Session {id: $session_id})
                WITH s
                CREATE (m:Message {
                    id: randomUUID(),
                    role: $role,
                    content: $content,
                    created_at: datetime()
                })
                MERGE (s)-[:HAS_MESSAGE]->(m)
                """,
                session_id=session_id,
                role=role,
                content=content,
            )

    async def get_messages(
        self, session_id: str, limit: int = 100
    ) -> List[Dict[str, Any]]:
        if not self.driver:
            return []

        async with self.driver.session() as session:
            result = await session.run(
                """
                MATCH (s:Session {id: $session_id})-[:HAS_MESSAGE]->(m:Message)
                RETURN m.role as role, m.content as content, m.created_at as created_at
                ORDER BY m.created_at DESC
                LIMIT $limit
                """,
                session_id=session_id,
                limit=limit,
            )
            records = await result.data()
            return [
                {
                    "role": r["role"],
                    "content": r["content"],
                    "created_at": r["created_at"].iso_format()
                    if r.get("created_at")
                    else None,
                }
                for r in records
            ]

    async def delete_session(self, session_id: str):
        if not self.driver:
            return

        async with self.driver.session() as session:
            await session.run(
                """
                MATCH (s:Session {id: $session_id})
                DETACH DELETE s
                """,
                session_id=session_id,
            )

    async def get_entities(self, session_id: str) -> List[Dict[str, Any]]:
        if not self.driver:
            return []

        async with self.driver.session() as session:
            result = await session.run(
                """
                MATCH (s:Session {id: $session_id})-[:HAS_MESSAGE]->()-[:MENTIONS]->(e:Entity)
                RETURN DISTINCT e.name as name, e.entity_type as entity_type
                """,
                session_id=session_id,
            )
            return await result.data()

    async def get_facts(self, session_id: str) -> List[Dict[str, Any]]:
        if not self.driver:
            return []

        async with self.driver.session() as session:
            result = await session.run(
                """
                MATCH (s:Session {id: $session_id})-[:HAS_MESSAGE]->()-[:HAS_FACT]->(f:Fact)
                RETURN f.subject as subject, f.predicate as predicate, f.object as object
                """,
                session_id=session_id,
            )
            return await result.data()
