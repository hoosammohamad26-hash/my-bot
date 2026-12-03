import os
import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, ContextTypes, filters

TOKEN = os.environ.get("GEMINI_KEY")
GEMINI_KEY = os.environ.get("GEMINI_KEY")
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_KEY}"

def ask_gemini(text):
    try:
        r = requests.post(GEMINI_URL, json={"contents":[{"parts":[{"text": text}]}]})
        return r.json()["candidates"][0]["content"]["parts"][0]["text"]
    except Exception as e:
        return f"صار خطأ: {e}"

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message and update.message.text:
        ans = ask_gemini(update.message.text)
        await update.message.reply_text(ans)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, reply))
app.run_polling()
