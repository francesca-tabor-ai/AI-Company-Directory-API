#!/bin/bash

# AI Company Directory API - Automated Setup Script
# This will copy all files to your local repo and get you ready to deploy

set -e  # Exit on any error

echo "🚀 AI Company Directory API - Automated Setup"
echo "=============================================="
echo ""

# Define paths
SOURCE_DIR="."  # Current directory (where you extracted the files)
TARGET_DIR="/Users/francescatabor/Documents/1.Technology/Github/API/AI-Company-Directory-API"

# Check if we're in the right place
if [ ! -f "README.md" ] || [ ! -f "QUICK_START.md" ]; then
    echo "❌ Error: Please run this script from the extracted AI-Company-Directory-API folder"
    echo ""
    echo "Steps:"
    echo "1. Download AI-Company-Directory-API.tar.gz"
    echo "2. Extract it"
    echo "3. cd into the extracted folder"
    echo "4. Run: bash setup.sh"
    exit 1
fi

echo "📁 Source directory: $SOURCE_DIR"
echo "📁 Target directory: $TARGET_DIR"
echo ""

# Create target directory if needed
if [ ! -d "$TARGET_DIR" ]; then
    echo "Creating target directory..."
    mkdir -p "$TARGET_DIR"
fi

# Copy all files
echo "📦 Copying files..."
echo ""

# Copy main files
cp -v README.md "$TARGET_DIR/"
cp -v QUICK_START.md "$TARGET_DIR/"
cp -v DEPLOYMENT.md "$TARGET_DIR/"
cp -v requirements.txt "$TARGET_DIR/"
cp -v .env.example "$TARGET_DIR/"
cp -v .gitignore "$TARGET_DIR/"

# Copy directories
echo ""
echo "📂 Copying directories..."
cp -rv src "$TARGET_DIR/"
cp -rv .github "$TARGET_DIR/"
mkdir -p "$TARGET_DIR/tests"
mkdir -p "$TARGET_DIR/docs"
mkdir -p "$TARGET_DIR/scripts"

echo ""
echo "✅ Files copied successfully!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "📍 Next Steps:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1️⃣  Navigate to your repo:"
echo "    cd $TARGET_DIR"
echo ""
echo "2️⃣  Create virtual environment:"
echo "    python3 -m venv venv"
echo "    source venv/bin/activate"
echo ""
echo "3️⃣  Install dependencies:"
echo "    pip install -r requirements.txt"
echo ""
echo "4️⃣  Configure environment:"
echo "    cp .env.example .env"
echo ""
echo "5️⃣  Start the API:"
echo "    python src/api/main.py"
echo ""
echo "6️⃣  Open in browser:"
echo "    http://localhost:8000/docs"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎯 Quick Deploy to Railway:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "1. Push to GitHub:"
echo "   git add ."
echo "   git commit -m 'AI Company Directory API - Initial commit'"
echo "   git push origin main"
echo ""
echo "2. Deploy:"
echo "   - Go to https://railway.app"
echo "   - New Project → GitHub repo"
echo "   - Select AI-Company-Directory-API"
echo "   - Deploy!"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "✨ You're all set! Time to make money! 💰"
echo ""
