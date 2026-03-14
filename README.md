# OpenContext

Open-source context engineering platform - a self-hosted alternative to Zep for building AI agents with long-term memory.

## Features

- 📊 **Temporal Knowledge Graph** - Build context-aware AI with episodic memory
- ⚡ **Sub-200ms Retrieval** - Hybrid vector + graph search
- 🔒 **Self-Hosted** - Your data never leaves your infrastructure
- 🔌 **Zep-Compatible API** - Drop-in replacement

## Quick Start

### 1. Run with Docker Compose

```bash
git clone https://github.com/yourusername/opencontext.git
cd opencontext
docker-compose up -d
```

### 2. Install Python SDK

```bash
pip install opencontext
```

### 3. Use in Your Code

```python
from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")

# Add messages
client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking in mountains"}
    ]
)

# Search memory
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
| GET | `/api/v1/memory/{session_id}/summary` | Get summary |
| DELETE | `/api/v1/memory/{session_id}` | Delete session |

## Architecture

```
┌─────────────┐
│  Next.js    │  Marketing Site
└─────────────┘
       │
       ▼
┌─────────────┐
│  FastAPI    │  Backend API
└─────────────┘
       │
  ┌────┴────┐
  ▼         ▼
Neo4j    Qdrant
KG        Vector
```

## Tech Stack

- **Frontend**: Next.js 14, Framer Motion
- **Backend**: FastAPI, Python 3.11
- **Database**: Neo4j (Knowledge Graph)
- **Vector Store**: Qdrant

## License

MIT License - see LICENSE file.
