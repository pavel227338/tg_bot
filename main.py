import telebot
import os
from dotenv import load_dotenv
load_dotenv()
#token = os.getenv("token2")
bot = telebot.TeleBot("8783295411:AAEveOJdV7_n-Ms0JuPjE9yU9BtSHIvUFs8")
@bot.message_handler(content_types = ['text'])
def normal_stock(message):
    bot.send_message(message.chat.id,message.text)
bot.polling(non_stop=True)