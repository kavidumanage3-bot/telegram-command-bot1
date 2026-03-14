from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = "8799375203:AAEbldBCM66UiShErsHzHxRO9nejgot7kO0"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🤖 Welcome to My Bot!")

async def products(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💎 Product List:\n1 Day - 100 LKR\n7 Day - 500 LKR")

async def id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    await update.message.reply_text(f"🆔 Your ID: {user_id}")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("products", products))
app.add_handler(CommandHandler("id", id))

app.run_polling()
