import os
import asyncio
import uuid
from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    filters,
    ContextTypes
)
from telegram.error import RetryAfter
from pydub import AudioSegment

import config

def box(title, body):
    return f"╭──〔 {title} 〕──╮\n{body}\n╰──────────────╯"

async def safe_edit(message, text):
    try:
        await message.edit_text(text)
    except RetryAfter as e:
        await asyncio.sleep(e.retry_after)
        await message.edit_text(text)
    except:
        pass

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        box(
            "🎙️ AUDIO BOOSTER",
            "➤ Send Voice → Get boosted voice\n"
            "➤ Send Audio → Get boosted audio\n\n"
            "⚙️ /setboost 0–50"
        )
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        box(
            "📖 COMMANDS",
            "/start - Start bot\n"
            "/setboost <value> - Set boost (0–50)\n\n"
            "💡 Best: 15–30"
        )
    )

async def set_boost(update: Update, context: ContextTypes.DEFAULT_TYPE):
    try:
        val = int(context.args[0])
        if 0 <= val <= 50:
            config.GAIN_DB = val
            await update.message.reply_text(f"🔊 Boost set → {config.GAIN_DB} dB")
        else:
            await update.message.reply_text("⚠️ Range: 0–50")
    except:
        await update.message.reply_text("Usage: /setboost 20")

def process_audio_chunks(input_path, is_voice):
    audio = AudioSegment.from_file(input_path)

    if config.NORMALIZE and audio.dBFS != float('-inf'):
        change = -20.0 - audio.dBFS
        audio = audio.apply_gain(change)

    chunks = []
    for i in range(0, len(audio), config.CHUNK_LENGTH_MS):
        chunk = audio[i:i + config.CHUNK_LENGTH_MS]
        chunk = chunk + config.GAIN_DB
        chunks.append(chunk)

    final_audio = sum(chunks)

    uid = str(uuid.uuid4())

    if is_voice:
        output = f"out_{uid}.ogg"
        final_audio.export(output, format="ogg", codec="libopus")
    else:
        output = f"out_{uid}.mp3"
        final_audio.export(output, format="mp3")

    return output

async def handle_audio(update: Update, context: ContextTypes.DEFAULT_TYPE):
    is_voice = update.message.voice is not None
    file_obj = update.message.voice or update.message.audio

    file = await context.bot.get_file(file_obj.file_id)

    uid = str(uuid.uuid4())
    input_file = f"in_{uid}"

    msg = await update.message.reply_text(
        box("⚡ PROCESSING", "Downloading...")
    )

    try:
        await file.download_to_drive(input_file)

        await safe_edit(msg, box("⚙️ PROCESSING", "Boosting audio..."))

        output_file = process_audio_chunks(input_file, is_voice)

        await safe_edit(msg, box("✅ COMPLETE", "Sending..."))

        if is_voice:
            await update.message.reply_voice(
                voice=open(output_file, "rb")
            )
        else:
            await update.message.reply_audio(
                audio=open(output_file, "rb")
            )

    except Exception as e:
        print("ERROR:", repr(e))
        await safe_edit(msg, box("❌ PROCESSING FAILED", "Please try again later."))

    finally:
        for f in os.listdir():
            if f.startswith("in_") or f.startswith("out_"):
                try:
                    os.remove(f)
                except:
                    pass

app = ApplicationBuilder().token(config.BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_cmd))
app.add_handler(CommandHandler("setboost", set_boost))

app.add_handler(MessageHandler(filters.VOICE | filters.AUDIO, handle_audio))

print("🔥 Bot Running (Final Stable Version)")
app.run_polling()
