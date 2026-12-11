import os

BOT_TOKEN = os.getenv("BOT_TOKEN", "").strip()
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is missing. Add it in Railway Variables.")

GAIN_DB = int(os.getenv("GAIN_DB", "20"))
NORMALIZE = os.getenv("NORMALIZE", "true").lower() in ("1", "true", "yes", "on")
CHUNK_LENGTH_MS = int(os.getenv("CHUNK_LENGTH_MS", "1000"))
