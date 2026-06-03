groq
pyTelegramBot

import os
import telebot
from groq import Groq
BOT_TOKEN = os.environ.get("8649741497:AAFlBGxCak-lpBR24Ph701sLjoYujfi56z8")
client = Groq(api_key=os.environ.get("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"))
bot = telebot.TeleBot(BOT_TOKEN)
@bot.message_handler(func=lambda m: True)
def reply(message):
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": message.text}]
    )
    bot.reply_to(message, response.choices[0].message.content)

print("Telegram Bot ready!")
bot.polling()

