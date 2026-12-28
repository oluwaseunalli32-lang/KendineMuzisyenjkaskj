import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message,
        "Merhaba! 👋\n\n"
        "Eğitici içeriklere, faydalı bilgilere "
        "ve yeni öğrenme fırsatlarına hoş geldin!\n\n"
        "Öğrenmeye başlamak için hazırsın! 📚"
    )

@bot.message_handler(commands=['help'])
def help_command(message):
    bot.reply_to(
        message,
        "Bu bot, eğitici içerikler ve faydalı bilgiler sunmak için hazırlanmıştır."
    )

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(
        message,
        "Mesajını aldım! 📚 Yeni bilgiler keşfetmeye devam et."
    )

bot.infinity_polling(skip_pending=True)
