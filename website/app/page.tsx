'use client'

import { motion } from 'framer-motion'
import styles from './page.module.css'

const features = [
  {
    icon: '🧠',
    title: 'Temporal Knowledge Graph',
    description: 'Build context-aware AI agents with episodic memory and entity relationships.'
  },
  {
    icon: '⚡',
    title: 'Sub-200ms Retrieval',
    description: 'Lightning-fast search with hybrid vector and graph retrieval.'
  },
  {
    icon: '🔒',
    title: 'Self-Hosted & Private',
    description: 'Deploy on your infrastructure. Your data never leaves your servers.'
  },
  {
    icon: '🔌',
    title: 'Zep-Compatible API',
    description: 'Drop-in replacement for Zep with the same API you know.'
  }
]

const steps = [
  {
    number: '01',
    title: 'Install SDK',
    description: 'pip install opencontext'
  },
  {
    number: '02',
    title: 'Add Messages',
    description: 'Send conversations to memory'
  },
  {
    number: '03',
    title: 'Query Context',
    description: 'Retrieve relevant memory'
  }
]

const comparisons = [
  { feature: 'Self-Hosted', opencontext: '✓', zep: '✓' },
  { feature: 'Open Source', opencontext: '✓', zep: 'Partial' },
  { feature: 'Free Forever', opencontext: '✓', zep: 'Paid' },
  { feature: 'Neo4j Integration', opencontext: '✓', zep: '✓' },
  { feature: 'Vector Search', opencontext: '✓', zep: '✓' },
  { feature: 'Graph RAG', opencontext: '✓', zep: '✓' }
]

export default function Home() {
  return (
    <main className={styles.main}>
      {/* Header */}
      <header className={styles.header}>
        <div className="container">
          <nav className={styles.nav}>
            <div className={styles.logo}>
              <span className={styles.logoIcon}>◈</span>
              <span>OpenContext</span>
            </div>
            <div className={styles.navLinks}>
              <a href="#features">Features</a>
              <a href="#how-it-works">How It Works</a>
              <a href="/docs">Docs</a>
              <a href="#pricing">Pricing</a>
            </div>
            <a href="https://github.com" className="btn btn-primary">
              Get Started
            </a>
          </nav>
        </div>
      </header>

      {/* Hero */}
      <section className={styles.hero}>
        <div className="container">
          <motion.div 
            className={styles.heroContent}
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.6 }}
          >
            <h1 className={styles.heroTitle}>
              Build AI Agents with
              <span className={styles.heroAccent}> Long-Term Memory</span>
            </h1>
            <p className={styles.heroSubtitle}>
              Open-source context engineering platform. Self-host Zep-compatible memory 
              for your AI agents with temporal knowledge graphs.
            </p>
            <div className={styles.heroCta}>
              <a href="https://github.com" className="btn btn-primary">
                Start Free
              </a>
              <a href="#how-it-works" className="btn btn-secondary">
                See How It Works
              </a>
            </div>
            <div className={styles.heroCode}>
              <code>
                pip install opencontext<br />
                client = OpenContext()<br />
                client.memory.add_messages(session_id="user1", messages=[&#123;"role": "user", "content": "I love hiking"&#125;])
              </code>
            </div>
          </motion.div>
        </div>
        <div className={styles.heroGlow}></div>
      </section>

      {/* Features */}
      <section id="features" className="section">
        <div className="container">
          <motion.div 
            className={styles.sectionHeader}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2>Everything you need for context-aware AI</h2>
            <p>Powerful features for building intelligent agents</p>
          </motion.div>
          <div className="grid grid-4">
            {features.map((feature, i) => (
              <motion.div 
                key={feature.title}
                className={styles.featureCard}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.1 }}
              >
                <div className={styles.featureIcon}>{feature.icon}</div>
                <h3>{feature.title}</h3>
                <p>{feature.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section id="how-it-works" className={`section ${styles.howItWorks}`}>
        <div className="container">
          <motion.div 
            className={styles.sectionHeader}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2>How It Works</h2>
            <p>Three simple steps to add memory to your AI</p>
          </motion.div>
          <div className="grid grid-3">
            {steps.map((step, i) => (
              <motion.div 
                key={step.number}
                className={styles.stepCard}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                viewport={{ once: true }}
                transition={{ delay: i * 0.15 }}
              >
                <div className={styles.stepNumber}>{step.number}</div>
                <h3>{step.title}</h3>
                <p>{step.description}</p>
              </motion.div>
            ))}
          </div>
        </div>
      </section>

      {/* Comparison */}
      <section className="section">
        <div className="container">
          <motion.div 
            className={styles.sectionHeader}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2>OpenContext vs Zep</h2>
            <p>See why developers choose OpenContext</p>
          </motion.div>
          <motion.div 
            className={styles.comparisonTable}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <table>
              <thead>
                <tr>
                  <th>Feature</th>
                  <th>OpenContext</th>
                  <th>Zep</th>
                </tr>
              </thead>
              <tbody>
                {comparisons.map((row) => (
                  <tr key={row.feature}>
                    <td>{row.feature}</td>
                    <td className={styles.check}>{row.opencontext}</td>
                    <td>{row.zep}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </motion.div>
        </div>
      </section>

      {/* Pricing */}
      <section id="pricing" className={`section ${styles.pricing}`}>
        <div className="container">
          <motion.div 
            className={styles.sectionHeader}
            initial={{ opacity: 0, y: 20 }}
            whileInView={{ opacity: 1, y: 0 }}
            viewport={{ once: true }}
          >
            <h2>Simple, Transparent Pricing</h2>
            <p>Start free, scale as you grow</p>
          </motion.div>
          <div className={styles.pricingGrid}>
            <motion.div 
              className={`${styles.pricingCard} ${styles.pricingHighlight}`}
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
            >
              <div className={styles.pricingBadge}>Most Popular</div>
              <h3>Self-Hosted</h3>
              <div className={styles.pricingPrice}>
                <span className={styles.pricingAmount}>Free</span>
              </div>
              <ul className={styles.pricingFeatures}>
                <li>✓ Unlimited sessions</li>
                <li>✓ Unlimited memory</li>
                <li>✓ Neo4j + Qdrant</li>
                <li>✓ Zep-compatible API</li>
                <li>✓ Python SDK</li>
                <li>✓ Community support</li>
              </ul>
              <a href="https://github.com" className="btn btn-primary" style={{ width: '100%' }}>
                Deploy Now
              </a>
            </motion.div>
            <motion.div 
              className={styles.pricingCard}
              initial={{ opacity: 0, scale: 0.95 }}
              whileInView={{ opacity: 1, scale: 1 }}
              viewport={{ once: true }}
              transition={{ delay: 0.1 }}
            >
              <h3>Enterprise</h3>
              <div className={styles.pricingPrice}>
                <span className={styles.pricingAmount}>Custom</span>
              </div>
              <ul className={styles.pricingFeatures}>
                <li>✓ Everything in Self-Hosted</li>
                <li>✓ SLA guarantee</li>
                <li>✓ Priority support</li>
                <li>✓ Custom integrations</li>
                <li>✓ Training</li>
                <li>✓ On-premise deployment</li>
              </ul>
              <a href="mailto:contact@opencontext.dev" className="btn btn-secondary" style={{ width: '100%' }}>
                Contact Sales
              </a>
            </motion.div>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className={styles.footer}>
        <div className="container">
          <div className={styles.footerContent}>
            <div className={styles.footerBrand}>
              <div className={styles.logo}>
                <span className={styles.logoIcon}>◈</span>
                <span>OpenContext</span>
              </div>
              <p>Open-source context engineering for AI agents.</p>
            </div>
            <div className={styles.footerLinks}>
              <div className={styles.footerCol}>
                <h4>Product</h4>
                <a href="#features">Features</a>
                <a href="#pricing">Pricing</a>
                <a href="/docs">Documentation</a>
              </div>
              <div className={styles.footerCol}>
                <h4>Community</h4>
                <a href="https://github.com">GitHub</a>
                <a href="https://discord.com">Discord</a>
                <a href="https://twitter.com">Twitter</a>
              </div>
            </div>
          </div>
          <div className={styles.footerBottom}>
            <p>© 2024 OpenContext. Open source under MIT license.</p>
          </div>
        </div>
      </footer>
    </main>
  )
}
