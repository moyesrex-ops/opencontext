"""
OpenContext - Zep-Compatible Context Engineering Platform
FastAPI Backend with Graphiti Temporal Knowledge Graph
"""

from fastapi import FastAPI, Depends, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import os

from app.api.v1 import memory, health
from app.services.graphiti import GraphitiService
from app.services.vector import QdrantService


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan handler for startup/shutdown"""

    # Neo4j configuration
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD", "password")

    # Qdrant configuration
    qdrant_uri = os.getenv("QDRANT_URI", "localhost:6333")

    # Initialize Graphiti (Temporal Knowledge Graph)
    try:
        app.state.graphiti = GraphitiService(
            neo4j_uri=neo4j_uri,
            neo4j_user=neo4j_user,
            neo4j_password=neo4j_password,
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
        )
        await app.state.graphiti.connect()
        print("✅ Graphiti connected successfully")
    except Exception as e:
        print(f"⚠️  Warning: Could not connect to Graphiti: {e}")
        app.state.graphiti = None

    # Initialize Qdrant (Vector Store)
    try:
        app.state.qdrant = QdrantService(qdrant_uri)
        print("✅ Qdrant connected successfully")
    except Exception as e:
        print(f"⚠️  Warning: Could not connect to Qdrant: {e}")
        app.state.qdrant = None

    yield

    # Shutdown
    if app.state.graphiti:
        await app.state.graphiti.close()
        print("✅ Graphiti connection closed")


app = FastAPI(
    title="OpenContext API",
    description="""
    Open-source context engineering platform with temporal knowledge graphs.
    
    ## Features
    
    - **Temporal Knowledge Graph**: Facts evolve over time, not just stored
    - **Entity Extraction**: Automatic extraction from conversations
    - **Hybrid Search**: Vector + Graph traversal for better results
    - **Zep-Compatible API**: Drop-in replacement for Zep
    
    ## Architecture
    
    Built on Graphiti (Zep's open-source library) for:
    - Episodic memory storage
    - Semantic entity graphs
    - Community detection
    - Temporal fact tracking
    """,
    version="0.2.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix="/api/v1", tags=["health"])
app.include_router(memory.router, prefix="/api/v1/memory", tags=["memory"])


async def get_api_key(x_api_key: str = Header(None)):
    """Dependency to validate API key if configured"""
    api_key = os.getenv("API_KEY")
    if api_key and x_api_key != api_key:
        raise HTTPException(status_code=401, detail="Invalid API key")
    return x_api_key


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "OpenContext API",
        "version": "0.2.0",
        "description": "Open-source context engineering platform",
        "docs": "/docs",
    }
