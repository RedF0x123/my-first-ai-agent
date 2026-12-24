# Deployment Guide

To have your JARVIS bot running 24/7, we will host it on a cloud platform.

## Recommended Free-Tier Hosts
1. **[Railway](https://railway.app/)**: Very beginner-friendly.
2. **[Render](https://render.com/)**: Good for hosting background services.

## Deployment Steps
1. **Create an account** on Railway or Render.
2. **Connect your GitHub repository** where this code is pushed.
3. **Set Environment Variables**: In your host's dashboard, add these under "Variables":
   - `DISCORD_TOKEN`: (Your bot token)
4. **Deploy**: The platform will automatically detect `requirements.txt` and install the dependencies, then run `python scripts/bot.py`.

Your bot will now be online constantly, listening for your `!status` and `!todo` commands!
