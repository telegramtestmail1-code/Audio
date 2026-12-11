# Audio Booster Telegram Bot — Railway

## Deploy
1. Upload all files in this folder to a GitHub repository.
2. Deploy the repository on Railway.
3. In Railway → service → Variables, add `BOT_TOKEN` with your BotFather token.
4. Optional variables:
   - `GAIN_DB=20`
   - `NORMALIZE=true`
   - `CHUNK_LENGTH_MS=1000`
5. Set the Railway Start Command to `python bot.py`.
6. Redeploy.

This bot uses Telegram polling. Use one running replica; no public domain or port is needed.

`audioop-lts` supplies the removed `audioop` module for Python 3.13+.
FFmpeg is installed by `nixpacks.toml` for Pydub.

Keep your bot token private.
