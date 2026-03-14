import '../globals.css'
import type { Metadata } from 'next'
import Link from 'next/link'

export const metadata: Metadata = {
  title: 'Documentation - OpenContext',
  description: 'Open-source context engineering platform documentation.',
}

export default function DocsPage() {
  return (
    <div style={{ display: 'flex', minHeight: '100vh' }}>
      <aside style={{ width: '280px', background: 'var(--color-surface)', borderRight: '1px solid var(--color-border)', padding: '30px', position: 'fixed', height: '100vh', overflowY: 'auto' }}>
        <div style={{ marginBottom: '40px' }}>
          <Link href="/" style={{ display: 'flex', alignItems: 'center', gap: '10px', fontFamily: 'var(--font-heading)', fontWeight: '600', fontSize: '18px' }}>
            <span style={{ color: 'var(--color-accent)' }}>◈</span>
            <span>OpenContext</span>
          </Link>
        </div>
        <div style={{ marginBottom: '30px' }}>
          <h4 style={{ fontSize: '12px', textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--color-text-secondary)', marginBottom: '12px' }}>Getting Started</h4>
          <ul style={{ listStyle: 'none' }}>
            <li style={{ marginBottom: '8px' }}><a href="#intro" style={{ color: 'var(--color-text-secondary)', fontSize: '14px' }}>Introduction</a></li>
            <li style={{ marginBottom: '8px' }}><a href="#quickstart" style={{ color: 'var(--color-text-secondary)', fontSize: '14px' }}>Quick Start</a></li>
          </ul>
        </div>
        <div style={{ marginBottom: '30px' }}>
          <h4 style={{ fontSize: '12px', textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--color-text-secondary)', marginBottom: '12px' }}>API Reference</h4>
          <ul style={{ listStyle: 'none' }}>
            <li style={{ marginBottom: '8px' }}><a href="#auth" style={{ color: 'var(--color-text-secondary)', fontSize: '14px' }}>Authentication</a></li>
            <li style={{ marginBottom: '8px' }}><a href="#memory" style={{ color: 'var(--color-text-secondary)', fontSize: '14px' }}>Memory Endpoints</a></li>
          </ul>
        </div>
      </aside>
      
      <main style={{ flex: '1', marginLeft: '280px', padding: '40px 60px' }}>
        <div style={{ maxWidth: '800px' }}>
          <section id="intro" style={{ marginBottom: '60px' }}>
            <h1 style={{ fontSize: '42px', marginBottom: '20px' }}>Introduction</h1>
            <p style={{ color: 'var(--color-text-secondary)', marginBottom: '16px', lineHeight: '1.7' }}>OpenContext is an open-source context engineering platform for building AI agents with long-term memory.</p>
          </section>

          <section id="quickstart" style={{ marginBottom: '60px' }}>
            <h2 style={{ fontSize: '32px', marginBottom: '20px', marginTop: '40px' }}>Quick Start</h2>
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Install the SDK</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>pip install opencontext</code></pre>
            
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Connect to Your Server</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{`from opencontext import OpenContext

client = OpenContext(base_url="http://localhost:8000")`}</code></pre>
            
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Add Messages</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{`client.memory.add_messages(
    session_id="user123",
    messages=[
        {"role": "user", "content": "I love hiking"}
    ]
)`}</code></pre>
          </section>

          <section id="auth" style={{ marginBottom: '60px' }}>
            <h2 style={{ fontSize: '32px', marginBottom: '20px', marginTop: '40px' }}>Authentication</h2>
            <p style={{ color: 'var(--color-text-secondary)', marginBottom: '16px', lineHeight: '1.7' }}>All API requests require an API key passed in the <code style={{ fontFamily: 'var(--font-mono)', background: 'var(--color-surface)', padding: '2px 8px', borderRadius: '4px', fontSize: '0.9em' }}>X-API-Key</code> header.</p>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{`curl -H "X-API-Key: your-api-key" \\
  http://localhost:8000/api/v1/health`}</code></pre>
          </section>

          <section id="memory" style={{ marginBottom: '60px' }}>
            <h2 style={{ fontSize: '32px', marginBottom: '20px', marginTop: '40px' }}>Memory Endpoints</h2>
            
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Add Messages</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{'POST /api/v1/memory/{session_id}/messages'}</code></pre>
            
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Get Messages</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{'GET /api/v1/memory/{session_id}/messages'}</code></pre>
            
            <h3 style={{ fontSize: '20px', marginBottom: '12px', marginTop: '24px' }}>Search</h3>
            <pre style={{ background: 'var(--color-surface)', border: '1px solid var(--color-border)', borderRadius: '12px', padding: '20px', overflowX: 'auto', margin: '16px 0' }}><code style={{ fontFamily: 'var(--font-mono)', fontSize: '14px', color: 'var(--color-accent)' }}>{'GET /api/v1/memory/{session_id}/search?query=hiking'}</code></pre>
          </section>
        </div>
      </main>
    </div>
  )
}
