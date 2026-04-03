#!/bin/bash

# Render Deployment Checklist & Quick Start

## ✅ GitHub Push Complete
Your repository is now at:
https://github.com/ranjeet3345/Real-Time-Tic-Tac-Toe-with-AI

## 🚀 Deploy to Render - Step by Step

### 1. Go to Render.com
- Visit: https://dashboard.render.com

### 2. Create a New "Blueprint" Service
- Click **"New +"** → **"Blueprint"**
- Connect your GitHub account (if not already done)
- Select: **ranjeet3345/Real-Time-Tic-Tac-Toe-with-AI**
- Render will auto-detect `render.yaml` and create services

### 3. Set Environment Variables
After creating the blueprint, go to **"Environment"** and add:

```
DEBUG=False
SECRET_KEY=(run: python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())")
ALLOWED_HOSTS=your-app-name.onrender.com
GEMINI_API_KEY=(leave blank or add your API key)
```

### 4. Deploy
- Click **"Deploy"**
- Wait 5-10 minutes for both web service and Redis to start
- Access your app at: `https://your-app-name.onrender.com`

## 📋 What Render Sets Up (from render.yaml)
- **Web Service**: Django app with Daphne server
- **Redis**: For WebSocket communication
- **Auto-deploy**: Push to GitHub = Auto deploy

## 🔑 Generate SECRET_KEY Locally
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## ⚠️ Important Notes
- Free tier: Spins down after 15 minutes of inactivity
- Static files: Already configured with WhiteNoise ✅
- Database: SQLite (works on free tier, but data resets on deploys)
- Redis: Included in free tier ✅

## 📱 After Deployment
- Test at your Render URL
- Check logs in Render dashboard if issues arise
- Monitor free tier usage

## 🆘 Troubleshooting
- **502 Error**: Check logs, app might still be starting
- **Static files not loading**: Already fixed with WhiteNoise
- **WebSocket errors**: Check Redis is connected
- **Database issues**: SQLite is stateless, data won't persist between deploys

Enjoy your live Tic-Tac-Toe game! 🎮
