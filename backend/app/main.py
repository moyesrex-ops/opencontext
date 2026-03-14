from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os

from app.api.v1 import memory, health
from app.services.graph import Neo4jService
from app.services.vector import QdrantService


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD", "password")

    qdrant_uri = os.getenv("QDRANT_URI", "localhost:6333")

    try:
        app.state.neo4j = Neo4jService(neo4j_uri, neo4j_user, neo4j_password)
        await app.state.neo4j.connect()
    except Exception as e:
        print(f"Warning: Could not connect to Neo4j: {e}")
        app.state.neo4j = None

    try:
        app.state.qdrant = QdrantService(qdrant_uri)
    except Exception as e:
        print(f"Warning: Could not connect to Qdrant: {e}")
        app.state.qdrant = None

    yield

    # Shutdown
    if app.state.neo4j:
        await app.state.neo4j.close()


app = FastAPI(
    title="OpenContext API",
    description="Open-source context engineering platform - Zep-compatible API",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(memory.router, prefix="/api/v1/memory", tags=["memory"])


async def get_api_key(x_api_key: str = Header(None)):
    api_key = os.getenv("API_KEY")
    if api_key and x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key
