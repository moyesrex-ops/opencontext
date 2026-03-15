# OpenContext - Zep Clone Specification

## Project Overview

**Project Name:** OpenContext  
**Type:** Open-source Context Engineering Platform  
**Core Functionality:** A self-hosted alternative to Zep for building AI agents with long-term memory. Provides temporal knowledge graphs using Graphiti (Zep's open-source library), entity extraction, and hybrid Graph RAG for context retrieval.  
**Target Users:** AI developers, startups, and companies needing privacy-focused, self-hosted memory solutions for AI agents.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                   Next.js Marketing Site                   │
│                    (Landing Page, Docs)                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                        │
│              (Zep-Compatible REST API)                    │
│  ┌─────────────────────────────────────────────────────┐  │
│  │              Graphiti Service (Core)                 │  │
│  │  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐   │  │
│  │  │  Episodic  │  │  Entity    │  │  Temporal  │   │  │
│  │  │  Memory    │  │  Extraction│  │    Facts   │   │  │
│  │  └─────────────┘  └─────────────┘  └─────────────┘   │  │
│  └─────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────┘
                              │
          ┌───────────────────┴───────────────────┐
          ▼                                       ▼
┌─────────────────────────┐           ┌─────────────────────────┐
│        Neo4j           │           │        Qdrant          │
│   (Knowledge Graph)   │           │   (Vector Store)       │
│                       │           │                       │
│ - Temporal Nodes      │           │ - Semantic Search     │
│ - Entity Relations    │           │ - Embeddings          │
│ - Fact Tracking      │           │ - Hybrid Retrieval     │
│                       │           │                       │
│ OR (faster option): │           │                       │
│      FalkorDB         │           │                       │
│  (496x faster)       │           │                       │
└─────────────────────────┘           └─────────────────────────┘
```

### Key Technology Decisions

| Component | Choice | Why |
|-----------|--------|-----|
| **Knowledge Graph Library** | **Graphiti** (graphiti-core) | Actual Zep open-source library - 23k+ stars, temporal KGs, LangGraph integration |
| **Graph Database** | **Neo4j** or **FalkorDB** | Neo4j: mature ecosystem. FalkorDB: 496x faster, multi-tenant free |
| **Vector Store** | **Qdrant** | Lower resource usage, excellent hybrid search, free tier |
| **Backend** | **FastAPI** | Fast, async, great for AI apps |
| **Website** | **Next.js** | Already built, deploys to Vercel free |

---

## Graphiti: The Core Innovation

Graphiti is Zep's open-source temporal knowledge graph library that makes this a **real** Zep clone:

### What makes Graphiti special:

1. **Temporal Knowledge Graphs**
   - Facts evolve over time, not just stored
   - Can track "Alice moved to NYC" then later "Alice moved to LA"
   - Queries can ask "what was true at time X?"

2. **Automatic Entity Extraction**
   - LLM extracts entities from conversations
   - Builds relationships automatically
   - No manual schema needed

3. **Hybrid Search**
   - Vector similarity (semantic)
   - Graph traversal (relationships)
   - Temporal ranking (recent facts weighted higher)

4. **Multi-tenancy**
   - Group-based isolation
   - FalkorDB has it in FREE tier

---

## UI/UX Specification

### Marketing Website Pages

#### 1. Landing Page (`/`)

**Layout:**
- **Header:** Logo left, nav center, "Get Started" button right
- **Hero:** Headline, subheadline, CTA buttons, hero illustration
- **Features Grid:** 4-column grid of core features
- **How It Works:** 3-step process with icons
- **Comparison:** Table comparing OpenContext vs Zep
- **Pricing:** Free tier highlighted, self-hosted options
- **Footer:** Links, social icons, copyright

**Color Palette:**
- Primary: `#0D0D0D` (near-black)
- Secondary: `#1A1A2E` (dark navy)
- Accent: `#E94560` (vibrant coral-red)
- Text Primary: `#FFFFFF`
- Text Secondary: `#A0A0B0`
- Surface: `#16161A`
- Border: `#2A2A35`

**Typography:**
- Headings: `"Clash Display", sans-serif` (from FontShare CDN)
- Body: `"Satoshi", sans-serif` (from FontShare CDN)
- Code: `"JetBrains Mono", monospace`

**Spacing:**
- Section padding: `120px` vertical
- Container max-width: `1280px`
- Grid gap: `32px`
- Card padding: `32px`

**Visual Effects:**
- Subtle grain texture overlay on hero
- Glow effect on accent buttons (`box-shadow: 0 0 40px rgba(233,69,96,0.3)`)
- Smooth hover transitions (`transition: all 0.3s ease`)
- Staggered fade-in animations on scroll

#### 2. Documentation Page (`/docs`)

**Layout:**
- Sidebar navigation (left, 280px width)
- Main content area (right)
- TOC on right side for long sections

**Content:**
- Getting Started guide
- API Reference (Zep-compatible)
- SDK Documentation
- Deployment Guide
- Architecture Overview

---

## Functionality Specification

### Core Features

#### 1. Memory Service (`/api/v1/memory`)

```python
# Add messages to memory (creates episode in Graphiti)
POST /api/v1/memory/{session_id}/messages
{
  "messages": [
    {
      "role": "user",
      "content": "I love hiking in mountains"
    }
  ]
}
# Response:
{
  "session_id": "user123",
  "episode_id": "uuid",
  "messages_added": 1,
  "entities_added": 2,
  "relationships_added": 1
}

# Search memory (hybrid: vector + graph + temporal)
GET /api/v1/memory/{session_id}/search?query=hiking

# Get entities
GET /api/v1/memory/{session_id}/entities

# Get facts (with temporal info)
GET /api/v1/memory/{session_id}/facts

# Get summary
GET /api/v1/memory/{session_id}/summary

# Delete session
DELETE /api/v1/memory/{session_id}
```

#### 2. Entity Extraction (via Graphiti)

- Extract entities from messages automatically using LLM
- Store entities in graph with relationships
- Support custom entity types
- Track entity properties over time

#### 3. Knowledge Graph (Graphiti + Neo4j/FalkorDB)

**Node Types (managed by Graphiti):**
- `Entity` - Extracted entities (people, places, things)
- `Episode` - Conversation episodes
- `Fact` - Extracted facts with temporal validity

**Relationships (managed by Graphiti):**
- `MENTIONS` - Episode mentions Entity
- `HAS_FACT` - Entity has Fact
- `RELATED_TO` - Entities related to each other

#### 4. Vector Search (Qdrant Integration)

- Store message embeddings via Graphiti
- Semantic similarity search
- Hybrid search (vector + keyword + graph)

#### 5. Python SDK

```python
from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")

# Add messages (triggers entity extraction)
client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking"}
    ]
)

# Search (hybrid)
results = client.memory.search(
    session_id="user123",
    query="hobbies"
)

# Get entities
entities = client.memory.get_entities(session_id="user123")
```

---

## Technical Stack

### Frontend
- **Framework:** Next.js 14 (App Router)
- **Styling:** CSS Modules + CSS Variables
- **Animations:** Framer Motion
- **Deployment:** Vercel (free)

### Backend
- **Framework:** FastAPI
- **Knowledge Graph:** Graphiti (graphiti-core)
- **Graph Database:** Neo4j or FalkorDB
- **Vector Store:** Qdrant (cloud free tier)
- **LLM:** OpenAI or Anthropic (for entity extraction)
- **Deployment:** Render/Railway (free tiers)

### SDK
- **Language:** Python
- **HTTP Client:** httpx
- **Distribution:** PyPI

---

## API Compatibility

OpenContext implements a Zep-compatible API layer:

| Zep Endpoint | OpenContext Endpoint | Status |
|--------------|---------------------|--------|
| `POST /v1/memory/{session_id}/messages` | ✅ Implemented | Done |
| `GET /v1/memory/{session_id}/messages` | ✅ Implemented | Done |
| `GET /v1/memory/{session_id}/search` | ✅ Implemented | Done |
| `GET /v1/memory/{session_id}/summary` | ✅ Implemented | Done |
| `DELETE /v1/memory/{session_id}` | ✅ Implemented | Done |
| `GET /v1/memory/{session_id}/facts` | ✅ Implemented | Done |
| `GET /v1/memory/{session_id}/entities` | ✅ Implemented | Done |

---

## Deployment

### Free Tier Options

| Service | Free Tier | Limits |
|---------|-----------|--------|
| **Neo4j AuraDB** | Yes | 50k nodes, 200k relationships |
| **Qdrant Cloud** | Yes | 1GB vector storage |
| **Railway** | Yes (with card) | $5 credit/month |
| **Render** | Yes | 750 hours/month |
| **Vercel** | Yes | 100GB bandwidth/month |

### Docker Compose (Local)

```bash
# Start all services
docker-compose up -d

# Services:
# - Neo4j: http://localhost:7474 (browser), bolt://localhost:7687
# - Qdrant: http://localhost:6333 (dashboard)
# - Backend: http://localhost:8000
# - Website: http://localhost:3000
```

---

## File Structure

```
opencontext/
├── website/                    # Next.js marketing site
│   ├── app/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   ├── globals.css
│   │   └── docs/
│   │       └── page.tsx
│   ├── components/
│   ├── public/
│   ├── package.json
│   └── next.config.js
│
├── backend/                   # FastAPI backend
│   ├── app/
│   │   ├── main.py           # App entry with Graphiti init
│   │   ├── api/
│   │   │   └── v1/
│   │   │       ├── memory.py # Zep-compatible endpoints
│   │   │       └── health.py
│   │   ├── services/
│   │   │   ├── graphiti.py   # Graphiti service (NEW!)
│   │   │   ├── graph.py       # Legacy Neo4j (deprecated)
│   │   │   └── vector.py     # Qdrant service
│   │   └── models/
│   │       └── schemas.py
│   ├── requirements.txt       # graphiti-core added!
│   └── Dockerfile
│
├── sdk/                      # Python SDK
│   ├── opencontext/
│   │   ├── __init__.py
│   │   ├── client.py
│   │   └── memory.py
│   ├── pyproject.toml
│   └── README.md
│
├── docker-compose.yml        # Local deployment
├── SPEC.md
└── README.md
```

---

## Acceptance Criteria

### Marketing Website
- [x] Landing page loads in < 2 seconds
- [x] All sections render correctly on mobile (375px)
- [x] CTA buttons have hover glow effect
- [x] Documentation page has working sidebar navigation
- [x] Dark theme applied consistently

### Backend API
- [x] All Zep-compatible endpoints return correct responses
- [x] Authentication via API key works
- [x] Graphiti integration working
- [x] Messages stored in knowledge graph
- [x] Entity extraction via LLM
- [x] Temporal fact tracking
- [x] Health check endpoint returns 200

### Python SDK
- [x] Can be installed via pip
- [x] Add messages method works
- [x] Search method works
- [x] Type hints included

### Deployment
- [x] Website deploys to Vercel automatically
- [x] Backend deploys to Render/Railway
- [x] Free tier limits not exceeded
- [x] Custom domain can be configured
