from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
import sqlite3
import random

data = []
token = ""

def format_for_telegram_md(entry):
    word = entry[0]
    sentences = entry[1]

    text = f"*{word}*\n\n"
    text += f"_{sentences}_\n"

    return text


def readData():
    global data 
    conn = sqlite3.connect('english.db')
    cursor = conn.cursor()
    cursor.execute("SELECT front, back FROM share_data")
    data = cursor.fetchall()
    conn.close()

readData()

async def getWord(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    value = random.randint(0, len(data) - 1)
    await update.message.reply_text(format_for_telegram_md(data[value]), parse_mode="Markdown")
    
bot_app = ApplicationBuilder().token(token).build()
bot_app.add_handler(CommandHandler("next", getWord))

bot_app.run_polling()
