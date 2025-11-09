import requests
import json
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# ✅ Replace with your Telegram Bot token
BOT_TOKEN = "8532735328:AAHcx9JqAnTHROPFgb0Cbn4SFRtSNV8hnko"

# ✅ Your API URL
API_URL = "https://danger-vip-key.shop/api.php&number=8789838066"
API_KEY = "8M3e140g6eA9nCNgmort0WskNnFzgcrD"   # change your key here if needed

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Send me a phone number to get number info from the database!")

async def get_number_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = update.message.text.strip()

    if not number.isdigit() or len(number) < 8:
        await update.message.reply_text("❌ Please send a valid phone number.")
        return

    try:
        # 🔹 Make API request
        params = {"key": API_KEY, "number": number}
        response = requests.get(API_URL, params=params, timeout=10)

        # 🔹 Parse JSON
        data = response.json()

        # 🔹 Format for Telegram reply
        formatted = json.dumps(data, indent=2, ensure_ascii=False)
        await update.message.reply_text(f"📱 **Number Info:**\n```json\n{formatted}\n```", parse_mode="Markdown")

    except Exception as e:
        await update.message.reply_text(f"⚠️ Error fetching info:\n`{e}`", parse_mode="Markdown")

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, get_number_info))

    print("🤖 Bot is running... send numbers to get info!")
    app.run_polling()

if __name__ == "__main__":
    main()