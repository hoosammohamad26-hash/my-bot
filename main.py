import os
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = os.getenv("BOT_TOKEN")

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message
    if not msg:
        return
    if msg.text:
        await msg.reply_text(f"🔴 {msg.text}")
    elif msg.caption:
        if msg.photo:
            await msg.reply_photo(photo=msg.photo[-1].file_id, caption=f"🔴 {msg.caption}")
        elif msg.video:
            await msg.reply_video(video=msg.video.file_id, caption=f"🔴 {msg.caption}")
    elif msg.photo:
        await msg.reply_photo(photo=msg.photo[-1].file_id, caption="🔴")

if __name__ == "__main__":
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.ALL, handle))
    print("Bot is running...")
    app.run_polling()
