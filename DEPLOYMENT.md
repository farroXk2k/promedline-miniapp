# ProMedLine Telegram Mini App - Deployment Guide

## БЫСТРАЯ ДЕПЛОЙКА НА RENDER.COM

### Backend:
1. Перейди на https://render.com
2. Create New → Web Service
3. Выбери GitHub repo
4. Настройки:
   - Runtime: Python 3.11
   - Build Command: `pip install -r backend/requirements.txt`
   - Start Command: `cd backend && gunicorn app:app --bind 0.0.0.0:$PORT`
5. Deploy

### Frontend:
1. Create New → Static Site
2. Build Command: `cd pro-med-line && npm install --legacy-peer-deps && npm run build`
3. Publish Directory: `pro-med-line/dist`
4. Deploy

Замени в BotFather URL на полученные от Render.

---

### ИЛИ ЛОКАЛЬНО ЧЕРЕЗ DOCKER:

\`\`\`bash
docker-compose up
\`\`\`

Backend: http://localhost:5000
Frontend: http://localhost:3000

