# OpenContext - Deployment Guide

## Quick Deploy (One-Click)

### Website (Vercel)
1. Go to: https://vercel.com/new
2. Select "Import Project"
3. Select your GitHub repository: `moyesrex-ops/opencontext`
4. Select "website" as the root directory
5. Click "Deploy"

### Backend (Render)
1. Go to: https://dashboard.render.com
2. Create a new "Web Service"
3. Connect your GitHub repository
4. Select "backend" as the root directory
5. Add environment variables:
   - `NEO4J_URI` - Neo4j Aura connection string
   - `NEO4J_USER` - Neo4j username
   - `NEO4J_PASSWORD` - Neo4j password
   - `QDRANT_URI` - Qdrant Cloud connection string
   - `API_KEY` - Your API key

### Free Database Services

#### Neo4j Aura (Free Tier)
1. Go to: https://neo4j.com/cloud/aura/
2. Create free account
3. Create new database
4. Copy connection string (bolt://...)

#### Qdrant Cloud (Free Tier)
1. Go to: https://cloud.qdrant.io/
2. Create free account
3. Create new cluster
4. Copy connection string

## Manual Deployment

### Local Development
```bash
# Clone the repo
git clone https://github.com/moyesrex-ops/opencontext.git
cd opencontext

# Start with Docker
docker-compose up -d
```

### Build for Production
```bash
# Build website
cd website
npm install
npm run build

# Build backend
cd ../backend
pip install -r requirements.txt
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| NEO4J_URI | Neo4j connection string | Yes |
| NEO4J_USER | Neo4j username | Yes |
| NEO4J_PASSWORD | Neo4j password | Yes |
| QDRANT_URI | Qdrant connection string | Yes |
| API_KEY | API authentication key | Yes |

## API Endpoints

Once deployed, the API will be available at:
- `https://your-backend-url.com/api/v1/`
- Health: `https://your-backend-url.com/api/v1/health`

## Support

For issues or questions, open an issue on GitHub:
https://github.com/moyesrex-ops/opencontext/issues
