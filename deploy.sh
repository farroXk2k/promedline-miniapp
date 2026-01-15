#!/bin/bash

# Быстрая инструкция по деплойке
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  PROMEDLINE TELEGRAM MINI APP - DEPLOY 🚀"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# 1. GitHub
echo "✅ STEP 1: GitHub Repository"
echo "   1. Перейди на https://github.com/new"
echo "   2. Repository name: promedline-miniapp"
echo "   3. Public"
echo "   4. Create repository"
echo ""
echo "   Скопируй URL репо и замени ниже:"
read -p "   GitHub URL (https://github.com/username/promedline-miniapp.git): " GITHUB_URL

cd /Users/farrox/Downloads/proMedLine-main

git remote remove origin 2>/dev/null || true
git remote add origin "$GITHUB_URL"
git branch -M main
git push -u origin main

echo "✅ Pushed to GitHub!"
echo ""

# 2. Render Backend
echo "✅ STEP 2: Render Backend Deploy"
echo "   1. Перейди на https://render.com"
echo "   2. Dashboard → New → Web Service"
echo "   3. Connect GitHub repo"
echo "   4. Name: promedline-backend"
echo "   5. Runtime: Python 3.11"
echo "   6. Build Command: cd backend && pip install -r requirements.txt"
echo "   7. Start Command: cd backend && gunicorn app:app --bind 0.0.0.0:\$PORT"
echo "   8. Create Web Service"
echo ""
read -p "   Backend URL (https://promedline-backend.onrender.com): " BACKEND_URL

# 3. Render Frontend
echo "✅ STEP 3: Render Frontend Deploy"
echo "   1. Dashboard → New → Static Site"
echo "   2. Connect same GitHub repo"
echo "   3. Build Command: cd pro-med-line && npm install --legacy-peer-deps && npm run build"
echo "   4. Publish Directory: pro-med-line/dist"
echo "   5. Deploy"
echo ""
read -p "   Frontend URL (https://promedline-frontend.onrender.com): " FRONTEND_URL

# Update .env
cd /Users/farrox/Downloads/proMedLine-main/pro-med-line
sed -i '' "s|VUE_APP_API_URL=.*|VUE_APP_API_URL=$BACKEND_URL|" .env.local

echo "✅ Updated .env.local"
echo ""

# 4. BotFather
echo "✅ STEP 4: Update BotFather"
echo "   1. Telegram: @BotFather"
echo "   2. /mybots → @promedlinetest_bot"
echo "   3. Edit Bot → Menu Button"
echo "   4. Set URL to: $FRONTEND_URL"
echo ""

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "  ✅ DEPLOYMENT COMPLETE!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "  Open Telegram: @promedlinetest_bot"
echo "  Click Mini App button"
echo ""
