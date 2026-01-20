# 🎯 GET STARTED IN 5 MINUTES

## Step 1: Download & Extract

1. Download `AI-Company-Directory-API.tar.gz` from the files above
2. Double-click to extract it (or use Terminal: `tar -xzf AI-Company-Directory-API.tar.gz`)
3. You should now have a folder called `AI-Company-Directory-API`

## Step 2: Run Setup Script

```bash
cd ~/Downloads/AI-Company-Directory-API
chmod +x setup.sh
./setup.sh
```

This will automatically copy all files to your repo!

## Step 3: Install & Run

```bash
cd /Users/francescatabor/Documents/1.Technology/Github/API/AI-Company-Directory-API

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure
cp .env.example .env

# Start API
python src/api/main.py
```

## Step 4: Test It

Open in your browser: **http://localhost:8000/docs**

You should see:
- ✅ Beautiful Swagger documentation
- ✅ 9 API endpoints listed
- ✅ "Try it out" buttons

## Step 5: Deploy to Railway

```bash
# Push to GitHub
git add .
git commit -m "AI Company Directory API - Ready to deploy"
git push origin main

# Then:
# 1. Go to https://railway.app
# 2. Sign in with GitHub
# 3. New Project → Deploy from GitHub
# 4. Select "AI-Company-Directory-API"
# 5. Add environment variables (copy from .env.example)
# 6. Deploy!
```

Your API will be live in 2 minutes! 🚀

## What If Something Goes Wrong?

### Can't run setup.sh?
Just copy files manually:
```bash
cp -r ~/Downloads/AI-Company-Directory-API/* /Users/francescatabor/Documents/1.Technology/Github/API/AI-Company-Directory-API/
```

### Python errors?
Make sure you have Python 3.9+:
```bash
python3 --version
```

### Import errors?
```bash
source venv/bin/activate
pip install -r requirements.txt --force-reinstall
```

### Port 8000 already in use?
Edit `.env` and change `API_PORT=8001`

## Quick Test Commands

Once your API is running:

```bash
# Test health endpoint
curl http://localhost:8000/health

# Search companies
curl "http://localhost:8000/api/v1/companies/search?q=AI&limit=5"

# Get statistics
curl http://localhost:8000/api/v1/stats/overview
```

## Next Steps

1. ✅ Run the scraper to get data:
   ```bash
   python src/scrapers/run_all.py
   ```

2. ✅ List on RapidAPI:
   - Go to https://rapidapi.com
   - Add your API
   - Set pricing tiers
   - Start earning!

3. ✅ Launch on ProductHunt:
   - Create post
   - Share your API
   - Get users!

---

**You're literally 5 minutes from having a live API! 🎉**

**Stop reading. Start doing! 💪**
