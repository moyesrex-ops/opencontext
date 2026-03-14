import '../globals.css'
import type { Metadata } from 'next'
import Link from 'next/link'

export const metadata: Metadata = {
  title: 'Documentation - OpenContext',
  description: 'Open-source context engineering platform documentation.',
}

const sections = [
  {
    title: 'Getting Started',
    items: [
      { label: 'Introduction', href: '#intro' },
      { label: 'Quick Start', href: '#quickstart' },
      { label: 'Installation', href: '#installation' },
    ]
  },
  {
    title: 'API Reference',
    items: [
      { label: 'Authentication', href: '#auth' },
      { label: 'Memory Endpoints', href: '#memory' },
      { label: 'Search', href: '#search' },
    ]
  },
  {
    title: 'SDK',
    items: [
      { label: 'Python SDK', href: '#python-sdk' },
      { label: 'JavaScript SDK', href: '#js-sdk' },
    ]
  },
  {
    title: 'Deployment',
    items: [
      { label: 'Docker', href: '#docker' },
      { label: 'Neo4j Setup', href: '#neo4j' },
      { label: 'Qdrant Setup', href: '#qdrant' },
    ]
  }
]

export default function DocsPage() {
  return (
    <div className="docs-layout">
      <aside className="docs-sidebar">
        <div className="docs-logo">
          <Link href="/">
            <span className="logo-icon">◈</span>
            <span>OpenContext</span>
          </Link>
        </div>
        <nav className="docs-nav">
          {sections.map((section) => (
            <div key={section.title} className="docs-section">
              <h4>{section.title}</h4>
              <ul>
                {section.items.map((item) => (
                  <li key={item.label}>
                    <a href={item.href}>{item.label}</a>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </nav>
      </aside>
      
      <main className="docs-main">
        <div className="docs-content">
          <section id="intro">
            <h1>Introduction</h1>
            <p>OpenContext is an open-source context engineering platform for building AI agents with long-term memory. It provides temporal knowledge graphs, entity extraction, and Graph RAG for context retrieval.</p>
          </section>

          <section id="quickstart">
            <h2>Quick Start</h2>
            <h3>1. Install the SDK</h3>
            <pre><code>pip install opencontext</code></pre>
            
            <h3>2. Connect to Your Server</h3>
            <pre><code>from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")</code></pre>
            
            <h3>3. Add Messages</h3>
            <pre><code>client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking in mountains"}
    ]
)</code></pre>
            
            <h3>4. Search Memory</h3>
            <pre><code>results = client.memory.search(
    session_id="user123",
    query="outdoor activities"
)
print(results)</code></pre>
          </section>

          <section id="installation">
            <h2>Installation</h2>
            <h3>Backend (Docker)</h3>
            <pre><code>docker run -d \\
  -p 8000:8000 \\
  -e NEO4J_URI=bolt://neo4j:7687 \\
  -e QDRANT_URI=localhost:6333 \\
  opencontext/backend:latest</code></pre>
            
            <h3>Python SDK</h3>
            <pre><code>pip install opencontext</code></pre>
          </section>

          <section id="auth">
            <h2>Authentication</h2>
            <p>All API requests require an API key passed in the <code>X-API-Key</code> header.</p>
            <pre><code>curl -H "X-API-Key: your-api-key" \\
  http://localhost:8000/api/v1/health</code></pre>
          </section>

          <section id="memory">
            <h2>Memory Endpoints</h2>
            
            <h3>Add Messages</h3>
            <pre><code>POST /api/v1/memory/{session_id}/messages</code></pre>
            <pre><code>{
  "messages": [
    {
      "role": "user",
      "content": "Hello, my name is John"
    }
  ]
}</code></pre>
            
            <h3>Get Messages</h3>
            <pre><code>GET /api/v1/memory/{session_id}/messages</code></pre>
            
            <h3>Delete Session</h3>
            <pre><code>DELETE /api/v1/memory/{session_id}</code></pre>
          </section>

          <section id="search">
            <h2>Search</h2>
            <pre><code>GET /api/v1/memory/{session_id}/search?query=hiking</code></pre>
            <pre><code>{
  "results": [
    {
      "message": "I love hiking in mountains",
      "score": 0.95,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ],
  "total": 1
}</code></pre>
          </section>

          <section id="python-sdk">
            <h2>Python SDK</h2>
            <pre><code>from opencontext import OpenContext

# Initialize client
client = OpenContext(
    base_url="http://localhost:8000",
    api_key="your-api-key"
)

# Add messages
client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking"},
        {"role": "assistant", "content": "That's great! Where do you hike?"}
    ]
)

# Search
results = client.memory.search(
    session_id="user123",
    query="outdoor activities"
)

# Get summary
summary = client.memory.get_summary(session_id="user123")</code></pre>
          </section>

          <section id="deployment">
            <h2>Deployment</h2>
            <h3>Docker Compose</h3>
            <pre><code>version: '3.8'

services:
  backend:
    image: opencontext/backend:latest
    ports:
      - "8000:8000"
    environment:
      - NEO4J_URI=bolt://neo4j:7687
      - QDRANT_URI=qdrant:6333
      - API_KEY=your-api-key

  neo4j:
    image: neo4j:5
    ports:
      - "7474:7474"
      - "7687:7687"
    environment:
      - NEO4J_AUTH=neo4j/password

  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"</code></pre>
          </section>
        </div>
      </main>

      <style jsx global>{`
        .docs-layout {
          display: flex;
          min-height: 100vh;
        }

        .docs-sidebar {
          width: 280px;
          background: var(--color-surface);
          border-right: 1px solid var(--color-border);
          padding: 30px;
          position: fixed;
          height: 100vh;
          overflow-y: auto;
        }

        .docs-logo {
          margin-bottom: 40px;
        }

        .docs-logo a {
          display: flex;
          align-items: center;
          gap: 10px;
          font-family: var(--font-heading);
          font-weight: 600;
          font-size: 18px;
        }

        .logo-icon {
          color: var(--color-accent);
        }

        .docs-section {
          margin-bottom: 30px;
        }

        .docs-section h4 {
          font-size: 12px;
          text-transform: uppercase;
          letter-spacing: 0.05em;
          color: var(--color-text-secondary);
          margin-bottom: 12px;
        }

        .docs-section ul {
          list-style: none;
        }

        .docs-section li {
          margin-bottom: 8px;
        }

        .docs-section a {
          color: var(--color-text-secondary);
          font-size: 14px;
          transition: color 0.2s;
        }

        .docs-section a:hover {
          color: var(--color-accent);
        }

        .docs-main {
          flex: 1;
          margin-left: 280px;
          padding: 40px 60px;
        }

        .docs-content {
          max-width: 800px;
        }

        .docs-content section {
          margin-bottom: 60px;
          scroll-margin-top: 100px;
        }

        .docs-content h1 {
          font-size: 42px;
          margin-bottom: 20px;
        }

        .docs-content h2 {
          font-size: 32px;
          margin-bottom: 20px;
          margin-top: 40px;
        }

        .docs-content h3 {
          font-size: 20px;
          margin-bottom: 12px;
          margin-top: 24px;
        }

        .docs-content p {
          color: var(--color-text-secondary);
          margin-bottom: 16px;
          line-height: 1.7;
        }

        .docs-content pre {
          background: var(--color-surface);
          border: 1px solid var(--color-border);
          border-radius: var(--radius-md);
          padding: 20px;
          overflow-x: auto;
          margin: 16px 0;
        }

        .docs-content code {
          font-family: var(--font-mono);
          font-size: 14px;
          color: var(--color-accent);
          background: none;
        }

        @media (max-width: 1024px) {
          .docs-sidebar {
            display: none;
          }
          .docs-main {
            margin-left: 0;
            padding: 30px 20px;
          }
        }
      `}</style>
    </div>
  )
}
