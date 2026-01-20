# 🤖 AI Company Directory API

The most comprehensive AI company database API - track AI startups, tools, funding, and market intelligence.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

## 🎯 What This API Does

This API aggregates AI company data from 50+ sources including:
- AI startup directories (ProductHunt, There's An AI For That, Futurepedia)
- Funding databases (Crunchbase, PitchBook)
- AI tool marketplaces (G2, Capterra)
- Research lab directories
- AI job boards

**Unique Feature:** Each company gets an **AI Visibility Score** (GEO score) showing how discoverable they are in ChatGPT, Claude, Perplexity, and other AI platforms.

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/francesca-tabor-ai/AI-Company-Directory-API.git
cd AI-Company-Directory-API

# Install dependencies (free!)
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your configuration
```

### Run the API Locally (Free!)

```bash
# Start the FastAPI server
python src/api/main.py

# API will be available at http://localhost:8000
# Documentation at http://localhost:8000/docs
```

### Run Scrapers (Free with GitHub Actions!)

```bash
# Manual scraper run
python src/scrapers/run_all.py

# Or use GitHub Actions (runs automatically daily)
# Just push to main branch - see .github/workflows/scrape.yml
```

## 📊 API Endpoints

### Core Endpoints

**Search Companies**
```bash
GET /api/v1/companies/search?q=AI+chatbot&limit=10
```

**Get Company Details**
```bash
GET /api/v1/companies/{company_id}
```

**List Companies by Category**
```bash
GET /api/v1/companies/category/{category_name}
```

**Get Trending Companies**
```bash
GET /api/v1/companies/trending?days=7
```

**Get Recently Added**
```bash
GET /api/v1/companies/recent?limit=20
```

### Advanced Endpoints

**AI Visibility Score**
```bash
GET /api/v1/companies/{company_id}/visibility-score
```

**Funding Data**
```bash
GET /api/v1/companies/{company_id}/funding
```

**Compare Companies**
```bash
POST /api/v1/companies/compare
Content-Type: application/json

{
  "company_ids": ["comp_123", "comp_456"]
}
```

## 🗄️ Data Schema

Each company in our database includes:

```json
{
  "id": "comp_12345",
  "name": "OpenAI",
  "description": "AI research and deployment company",
  "website": "https://openai.com",
  "founded_year": 2015,
  "headquarters": "San Francisco, CA",
  "categories": ["LLM", "Research Lab", "API Provider"],
  "funding": {
    "total_raised": "11.3B USD",
    "last_round": "Series C",
    "last_round_date": "2023-01-15",
    "investors": ["Microsoft", "Sequoia Capital"]
  },
  "team_size": "500-1000",
  "visibility_score": {
    "overall": 98,
    "chatgpt": 100,
    "claude": 95,
    "perplexity": 97,
    "gemini": 96
  },
  "products": [
    {
      "name": "ChatGPT",
      "description": "Conversational AI assistant",
      "url": "https://chat.openai.com"
    }
  ],
  "social_media": {
    "twitter": "@OpenAI",
    "linkedin": "company/openai"
  },
  "sources": [
    {
      "name": "Crunchbase",
      "url": "https://crunchbase.com/organization/openai",
      "last_updated": "2024-01-20"
    }
  ],
  "last_updated": "2024-01-20T10:30:00Z"
}
```

## 💰 Pricing (When Listed on RapidAPI)

- **Free Tier**: 50 companies/month
- **Starter**: $29/month - 1,000 companies
- **Growth**: $99/month - 10,000 companies
- **Enterprise**: Custom pricing - Full database + webhooks

## 🛠️ Tech Stack (100% Free!)

- **Language**: Python 3.9+
- **Web Scraping**: BeautifulSoup4, Scrapy
- **API Framework**: FastAPI
- **Database**: Supabase (PostgreSQL) - Free 500MB tier
- **Hosting**: Railway/Vercel - Free tier
- **CI/CD**: GitHub Actions - Free 2,000 minutes/month
- **Documentation**: Swagger/OpenAPI (auto-generated)

## 📁 Project Structure

```
AI-Company-Directory-API/
├── src/
│   ├── scrapers/           # Web scrapers for each source
│   │   ├── producthunt_scraper.py
│   │   ├── crunchbase_scraper.py
│   │   ├── futurepedia_scraper.py
│   │   └── run_all.py
│   ├── api/                # FastAPI application
│   │   ├── main.py
│   │   ├── routes/
│   │   └── middleware/
│   ├── models/             # Data models
│   │   ├── company.py
│   │   └── schemas.py
│   ├── utils/              # Helper functions
│   │   ├── data_cleaner.py
│   │   ├── deduplicator.py
│   │   └── visibility_scorer.py
│   └── data/               # Scraped data storage (JSON)
├── tests/                  # Unit tests
├── docs/                   # Additional documentation
├── scripts/                # Utility scripts
├── .github/workflows/      # GitHub Actions
├── requirements.txt
├── .env.example
└── README.md
```

## 🔧 Configuration

Create a `.env` file:

```env
# API Configuration
API_HOST=0.0.0.0
API_PORT=8000
API_KEY=your_secret_api_key_here

# Database (Supabase - Free)
DATABASE_URL=postgresql://user:password@host:5432/dbname

# Scraper Settings
SCRAPER_USER_AGENT=Mozilla/5.0 (Windows NT 10.0; Win64; x64)
SCRAPER_DELAY=2
MAX_RETRIES=3

# Optional: If you want to use proxies (for scale)
# PROXY_LIST=proxy1.com:8080,proxy2.com:8080
```

## 🚀 Deployment

### Option 1: Railway (Free Tier - Recommended)

1. Fork this repo
2. Connect to Railway: https://railway.app
3. Deploy from GitHub
4. Set environment variables in Railway dashboard
5. Done! Your API is live.

### Option 2: Vercel (Free Tier)

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel --prod
```

### Option 3: Render (Free Tier)

1. Connect repo at https://render.com
2. Choose "Web Service"
3. Build command: `pip install -r requirements.txt`
4. Start command: `python src/api/main.py`

## 🤝 Contributing

We welcome contributions! Here's how:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-source`)
3. Add a new scraper or improve existing ones
4. Submit a pull request

**Want to add a new data source?** 
- Create a new scraper in `src/scrapers/`
- Follow the pattern in existing scrapers
- Add documentation for the new source

## 📜 License

MIT License - feel free to use this for commercial purposes!

## 🙏 Credits

Built by [Francesca Tabor](https://github.com/francesca-tabor-ai) - AI Visibility Engineer specializing in Generative Engine Optimization (GEO).

**Connect:**
- LinkedIn: [Francesca Tabor](https://linkedin.com/in/francesca-tabor)
- Website: [Azoma.ai](https://azoma.ai)

## ⚖️ Legal & Ethics

- We only scrape **publicly available data**
- We respect `robots.txt` and rate limits
- We attribute all data sources
- We comply with GDPR/CCPA
- No personal data collection without consent

## 🔮 Roadmap

- [x] Initial 10 scrapers
- [ ] 50+ data sources
- [ ] Real-time updates via webhooks
- [ ] Company comparison API
- [ ] Funding trend analysis
- [ ] AI market intelligence reports
- [ ] MCP server wrapper (AI agent integration)
- [ ] GraphQL API option

## 📞 Support

- Open an issue: [GitHub Issues](https://github.com/francesca-tabor-ai/AI-Company-Directory-API/issues)
- Email: francesca@azoma.ai

---

**⭐ Star this repo if you find it useful!**
