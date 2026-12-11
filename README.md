# Audio Booster Telegram Bot — Railway

## Files
- `bot.py`: your uploaded bot
- `config.py`: reads the bot token and audio settings from environment variables
- `requirements.txt`: Python dependencies
- `nixpacks.toml`: installs FFmpeg, required by pydub
- `Procfile`: worker process definition

## Railway deployment
1. Upload this project to a GitHub repository.
2. In Railway, create a new project and deploy the GitHub repository.
3. Open the service's **Variables** tab and add:
   - `BOT_TOKEN` = your Telegram bot token from BotFather
   - Optional: `GAIN_DB` = `20`
   - Optional: `NORMALIZE` = `true`
   - Optional: `CHUNK_LENGTH_MS` = `1000`
4. In **Settings → Deploy**, set the Start Command to:
   `python bot.py`
5. Redeploy and check the deployment logs. You should see:
   `🔥 Bot Running (Final Stable Version)`

Use a Railway Worker service / non-public service. This bot uses Telegram polling and does not need a public domain or port.

Do not publish your bot token or commit it into GitHub.
