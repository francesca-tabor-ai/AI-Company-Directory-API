# 🚀 Deployment Guide - AI Company Directory API

## Zero-Cost Deployment Options

### Option 1: Railway (Recommended - Easiest)

**Why Railway:**
- Free $5 credit monthly (enough for small API)
- Automatic HTTPS
- Easy GitHub integration
- PostgreSQL database if needed

**Steps:**

1. **Push to GitHub** (if not already done):
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

2. **Deploy to Railway**:
   - Go to https://railway.app
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repo
   - Railway auto-detects Python
   - Add environment variables in Railway dashboard
   - Deploy!

3. **Set Environment Variables** in Railway:
```
API_HOST=0.0.0.0
API_PORT=8000
USE_JSON_STORAGE=true
JSON_DATA_PATH=/app/src/data/companies.json
```

4. **Your API will be live at**: `https://your-project.up.railway.app`

---

### Option 2: Render (Free Tier)

**Steps:**

1. Create `render.yaml`:
```yaml
services:
  - type: web
    name: ai-company-directory-api
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: python src/api/main.py
    envVars:
      - key: API_PORT
        value: 10000
      - key: USE_JSON_STORAGE
        value: true
```

2. Push to GitHub

3. Go to https://render.com → New Web Service
4. Connect your repo
5. Render auto-detects Python
6. Deploy!

---

### Option 3: Vercel (For Serverless)

Requires slight modification for serverless:

1. Create `vercel.json`:
```json
{
  "builds": [
    {
      "src": "src/api/main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "src/api/main.py"
    }
  ]
}
```

2. Install Vercel CLI:
```bash
npm i -g vercel
```

3. Deploy:
```bash
vercel --prod
```

---

## Local Development

### 1. Clone & Setup

```bash
git clone https://github.com/francesca-tabor-ai/AI-Company-Directory-API.git
cd AI-Company-Directory-API

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Edit .env with your settings
```

### 2. Run Scrapers

```bash
# Run all scrapers
python src/scrapers/run_all.py

# Or test individual scraper
python src/scrapers/producthunt_scraper.py
```

### 3. Start API Server

```bash
python src/api/main.py

# API will be available at:
# http://localhost:8000

# Documentation at:
# http://localhost:8000/docs
```

### 4. Test Endpoints

```bash
# Health check
curl http://localhost:8000/health

# Search companies
curl http://localhost:8000/api/v1/companies/search?q=chatbot&limit=5

# Get trending
curl http://localhost:8000/api/v1/companies/trending?days=7
```

---

## GitHub Actions Setup (Automated Scraping)

Already configured! Just push to GitHub:

```bash
git push origin main
```

**What happens:**
- GitHub Actions runs daily at 2 AM UTC (FREE - 2,000 minutes/month)
- Scrapers collect new data
- Data auto-commits to your repo
- Your API stays updated automatically!

**To manually trigger:**
- Go to GitHub → Actions tab
- Select "Daily AI Company Scraper"
- Click "Run workflow"

---

## Upgrading to PostgreSQL (Optional)

When you outgrow JSON storage:

**Free PostgreSQL Options:**
1. **Supabase** - 500MB free - https://supabase.com
2. **ElephantSQL** - 20MB free - https://elephantsql.com
3. **Railway** - Included with $5 credit

**Steps to upgrade:**

1. Get PostgreSQL URL from provider

2. Update `.env`:
```env
USE_JSON_STORAGE=false
DATABASE_URL=postgresql://user:pass@host:5432/db
```

3. Create database schema:
```bash
# Create tables (SQL script needed - can add later)
# For now, JSON works great!
```

---

## Listing on RapidAPI

### 1. Prepare API Documentation

Your FastAPI auto-generates Swagger docs at `/docs`
- Export OpenAPI spec: `http://localhost:8000/openapi.json`

### 2. Create RapidAPI Account

- Go to https://rapidapi.com/developer
- Click "Add New API"

### 3. Configure Listing

**Basic Info:**
- Name: AI Company Directory API
- Description: (Copy from README)
- Category: Data
- Base URL: Your deployment URL

**Endpoints:**
Import from OpenAPI spec or add manually

**Pricing Plans:**
- Free: 50 requests/month
- Starter: $29/month - 1,000 requests
- Growth: $99/month - 10,000 requests
- Enterprise: Custom

### 4. Test & Publish

- Test endpoints in RapidAPI console
- Submit for review
- Go live!

---

## Monitoring & Maintenance

### Free Monitoring Tools:

1. **UptimeRobot** - https://uptimerobot.com
   - Monitor API uptime
   - Free for 50 monitors

2. **Sentry** - https://sentry.io
   - Error tracking
   - Free for 5K events/month

3. **Railway/Render Logs**
   - Built-in logging
   - View in dashboard

### Regular Tasks:

- [ ] Check GitHub Actions logs weekly
- [ ] Review scraped data quality monthly
- [ ] Update scrapers if source websites change
- [ ] Monitor API usage on RapidAPI

---

## Scaling Up

### When You Need More:

1. **More Data Sources**
   - Add scrapers to `src/scrapers/`
   - Follow pattern in `producthunt_scraper.py`
   - Add to `run_all.py`

2. **Better Infrastructure**
   - Upgrade Railway to paid ($5/month)
   - Use Supabase PostgreSQL
   - Add Redis caching

3. **Advanced Features**
   - Real-time webhooks
   - GraphQL API
   - Company comparison tool
   - Market intelligence reports

---

## Troubleshooting

### API Won't Start

```bash
# Check Python version (need 3.9+)
python --version

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check environment variables
cat .env
```

### Scrapers Fail

```bash
# Test individual scraper
python src/scrapers/producthunt_scraper.py

# Check website hasn't changed structure
# May need to update scraper selectors
```

### GitHub Actions Fails

- Check Actions tab for error logs
- Ensure all files committed
- Verify requirements.txt has all dependencies

---

## Next Steps

1. ✅ Deploy API (Railway/Render/Vercel)
2. ✅ Set up GitHub Actions
3. ✅ List on RapidAPI
4. 📈 Add more data sources
5. 🎯 Market your API
6. 💰 Get customers!

---

## Support

- **Issues**: https://github.com/francesca-tabor-ai/AI-Company-Directory-API/issues
- **Email**: francesca@azoma.ai

Good luck! 🚀
