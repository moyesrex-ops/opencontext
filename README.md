# OpenContext

Open-source context engineering platform - a self-hosted alternative to Zep for building AI agents with long-term memory. Built on **Graphiti** (Zep's open-source library).

## Features

- 📊 **Temporal Knowledge Graph** - Facts evolve over time, not just stored
- 🤖 **Automatic Entity Extraction** - LLM extracts entities from conversations  
- ⚡ **Sub-200ms Retrieval** - Hybrid vector + graph + temporal search
- 🔒 **Self-Hosted** - Your data never leaves your infrastructure
- 🔌 **Zep-Compatible API** - Drop-in replacement

## Quick Start

### 1. Run with Docker Compose (Local)

```bash
git clone https://github.com/moyesrex-ops/opencontext.git
cd opencontext
docker-compose up -d
```

Services:
- Backend: http://localhost:8000
- FalkorDB: http://localhost:7474
- Qdrant: http://localhost:6333

### 2. Deploy to Production

**Render** (Backend):
```bash
# Connect your GitHub repo to Render
# Set environment variables:
NEO4J_URI=bolt://your-neo4j-cloud:7687
NEO4J_USER=neo4j
NEO4J_PASSWORD=your-password
QDRANT_URI=your-qdrant-cloud:6333
```

**Vercel** (Website):
```bash
# Push to GitHub - auto-deploys
```

### 3. Install Python SDK

```bash
pip install opencontext
```

### 4. Use in Your Code

```python
from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")

# Add messages (triggers entity extraction)
client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking in mountains"}
    ]
)

# Search memory (hybrid: vector + graph + temporal)
results = client.memory.search(
    session_id="user123",
    query="outdoor activities"
)
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/v1/memory/{session_id}/messages` | Add messages |
| GET | `/api/v1/memory/{session_id}/messages` | Get messages |
| GET | `/api/v1/memory/{session_id}/search` | Search memory |
| GET | `/api/v1/memory/{session_id}/entities` | Get entities |
| GET | `/api/v1/memory/{session_id}/facts` | Get facts (temporal) |
| GET | `/api/v1/memory/{session_id}/summary` | Get summary |
| DELETE | `/api/v1/memory/{session_id}` | Delete session |

## Architecture

```
┌─────────────┐
│  Next.js    │  Marketing Site (Vercel)
└─────────────┘
       │
       ▼
┌─────────────┐
│  FastAPI    │  Backend API
└─────────────┘
       │
   ┌───┴───┐
   ▼       ▼
FalkorDB  Qdrant
(Graph)   (Vector)

Graphiti handles:
- Episodic memory
- Entity extraction (LLM)
- Temporal fact tracking
- Hybrid search
```

## Tech Stack

- **Frontend**: Next.js 14, CSS Modules
- **Backend**: FastAPI, Python 3.11
- **Knowledge Graph**: Graphiti + FalkorDB (496x faster than Neo4j)
- **Vector Store**: Qdrant

## Why Graphiti?

Graphiti is Zep's open-source temporal knowledge graph library:

1. **Temporal Facts** - Track how information changes over time
2. **Auto Entity Extraction** - No manual schema needed
3. **Hybrid Search** - Vector + Graph + Temporal ranking
4. **Multi-tenant** - FalkorDB supports it in free tier

## License

MIT License
