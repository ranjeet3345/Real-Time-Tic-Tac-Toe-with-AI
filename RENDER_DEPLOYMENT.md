# Render Deployment Guide for TicTacToe

## Step 1: Push to GitHub
```bash
git init
git add .
git commit -m "Prepare for Render deployment"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/TicTacToe.git
git push -u origin main
```

## Step 2: Set Up Render Account
1. Go to [render.com](https://render.com)
2. Sign up with GitHub (recommended)
3. Connect your GitHub account

## Step 3: Deploy Using render.yaml
1. In Render Dashboard, click **New** → **Blueprint**
2. Select your GitHub repository
3. Render will automatically detect `render.yaml` and set up:
   - Web service (TicTacToe app)
   - Redis instance

## Step 4: Configure Environment Variables
On Render Dashboard for the Web Service:
1. Go to **Environment**
2. Add these variables:
   ```
   DEBUG = False
   SECRET_KEY = (generate a secure key)
   ALLOWED_HOSTS = your-app.onrender.com
   GEMINI_API_KEY = (your API key, optional)
   ```

## Step 5: Generate SECRET_KEY
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

## Step 6: Deploy
Push to GitHub and Render will automatically deploy:
```bash
git push
```

## Verify Deployment
- Check logs in Render Dashboard
- Visit `https://your-app.onrender.com`
- App might take 30-60 seconds to start on free tier

## Troubleshooting
- **502 errors**: Check logs, might be slow startup
- **Connection refused**: Ensure Redis service is running
- **Static files missing**: Already configured with WhiteNoise

## Free Tier Notes
- Web service sleeps after 15 min inactivity
- Shared Redis instance
- Limited resources
- Perfect for testing!

## Production Checklist
- [ ] Push to GitHub
- [ ] Create render.yaml blueprint
- [ ] Set SECRET_KEY in Render
- [ ] Set ALLOWED_HOSTS correctly
- [ ] Test deployment
- [ ] Check logs for errors
