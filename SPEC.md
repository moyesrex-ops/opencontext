# OpenContext - Zep Clone Specification

## Project Overview

**Project Name:** OpenContext  
**Type:** Open-source Context Engineering Platform  
**Core Functionality:** A self-hosted alternative to Zep for building AI agents with long-term memory. Provides temporal knowledge graphs, entity extraction, and Graph RAG for context retrieval.  
**Target Users:** AI developers, startups, and companies needing privacy-focused, self-hosted memory solutions for AI agents.

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Next.js Marketing Site                   │
│                     (Landing Page, Docs)                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                      FastAPI Backend                         │
│              (Zep-Compatible REST API)                     │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐ │
│  │  Memory    │  │   Entity    │  │   Search/Retrieval  │ │
│  │  Service   │  │  Extraction │  │      Service        │ │
│  └─────────────┘  └─────────────┘  └─────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
                              │
              ┌───────────────┴───────────────┐
              ▼                               ▼
┌─────────────────────────┐     ┌─────────────────────────┐
│      Neo4j             │     │       Qdrant           │
│  (Knowledge Graph)      │     │    (Vector Store)       │
│  - Episodic Memory     │     │  - Semantic Search     │
│  - Entity Graph        │     │  - Embeddings          │
│  - Communities         │     │                        │
└─────────────────────────┘     └─────────────────────────┘
```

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
# Add messages to memory
POST /api/v1/memory/{session_id}/messages
{
  "messages": [
    {
      "role": "user",
      "content": "I love hiking in mountains"
    }
  ]
}

# Search memory
GET /api/v1/memory/{session_id}/search?query=hiking

# Get memory summary
GET /api/v1/memory/{session_id}/summary

# Delete session
DELETE /api/v1/memory/{session_id}
```

#### 2. Entity Extraction

- Extract entities from messages automatically using LLM
- Store entities in Neo4j graph with relationships
- Support custom entity types

#### 3. Knowledge Graph (Neo4j Integration)

**Node Types:**
- `User` - Conversation participants
- `Entity` - Extracted entities (people, places, things)
- `Message` - Chat messages
- `Fact` - Extracted facts
- `Community` - Entity clusters

**Relationship Types:**
- `MENTIONS` - Message mentions Entity
- `HAS_FACT` - Entity has Fact
- `RELATED_TO` - Entities related to each other
- `PART_OF` - Entity belongs to Community

#### 4. Vector Search (Qdrant Integration)

- Store message embeddings
- Semantic similarity search
- Hybrid search (vector + keyword)

#### 5. Python SDK

```python
from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")

# Add messages
client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking"}
    ]
)

# Search
results = client.memory.search(
    session_id="user123",
    query="hobbies"
)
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
- **Database:** Neo4j (Aura free tier)
- **Vector Store:** Qdrant (cloud free tier)
- **Deployment:** Render/Railway (free tiers)

### SDK
- **Language:** Python
- **HTTP Client:** httpx
- **Distribution:** PyPI

---

## API Compatibility

OpenContext will implement a Zep-compatible API layer:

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

## Acceptance Criteria

### Marketing Website
- [ ] Landing page loads in < 2 seconds
- [ ] All sections render correctly on mobile (375px)
- [ ] CTA buttons have hover glow effect
- [ ] Documentation page has working sidebar navigation
- [ ] Dark theme applied consistently

### Backend API
- [ ] All Zep-compatible endpoints return correct responses
- [ ] Authentication via API key works
- [ ] Messages are stored in Neo4j
- [ ] Search returns relevant results from Qdrant
- [ ] Health check endpoint returns 200

### Python SDK
- [ ] Can be installed via pip
- [ ] Add messages method works
- [ ] Search method works
- [ ] Type hints included

### Deployment
- [ ] Website deploys to Vercel automatically
- [ ] Backend deploys to Render/Railway
- [ ] Free tier limits are not exceeded
- [ ] Custom domain can be configured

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
├── backend/                    # FastAPI backend
│   ├── app/
│   │   ├── main.py
│   │   ├── api/
│   │   │   └── v1/
│   │   │       └── memory.py
│   │   ├── services/
│   │   │   ├── memory.py
│   │   │   ├── graph.py
│   │   │   └── vector.py
│   │   └── models/
│   ├── requirements.txt
│   └── Dockerfile
│
├── sdk/                        # Python SDK
│   ├── opencontext/
│   │   ├── __init__.py
│   │   ├── client.py
│   │   └── memory.py
│   ├── pyproject.toml
│   └── README.md
│
├── SPEC.md
└── README.md
```
