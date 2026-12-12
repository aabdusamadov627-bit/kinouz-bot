import telebot
from telebot import types

TOKEN ="9166232048:AAG5f1ERQbDxkYoldGc2PbpLasyi355sgfA"
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "Salom! Kinouz bot ishlayapti! 🎬")

@bot.message_handler(func=lambda m: True)
def all_msg(m):
    bot.send_message(m.chat.id, "Xabar keldi: " + m.text)

bot.infinity_polling()
