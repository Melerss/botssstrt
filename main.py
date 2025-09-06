from config import token
import telebot
import random
from random import choice


bot = telebot.TeleBot(token)



@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, """\
Hi there, I am EchoBot.
I am here to echo your kind words back to you. Just say anything nice and I'll say the exact same thing to you!\
""")
@bot.message_handler(commands=['lotery'])
def send_lotery(message):
    lotery = random.randint(51, 51)
    bot.reply_to(message, f"Твой лотерейный билет: {lotery}")
    if lotery == 51:
        bot.send_message(message.chat.id, "Ты выйграл 1000 рублей!")
    else:
        bot.send_message(message.chat.id, "Ты проиграл!")

@bot.message_handler(commands=['coin'])
def coin_handler(message):
    coin = choice(["ОРЕЛ", "РЕШКА"])
    bot.reply_to(message, coin)

@bot.message_handler(commands=['joke'])
def send_welcome(message):
    jokes = ["Колобок повесился", 'Как заставить змею плакать? — Отобрать у нее погремушку', "Зачем птицы летают в теплые края? — Потому что идти пешком долго"]
    bot.reply_to(message, random.choice(jokes))  


# Handle all other messages with content_type 'text' (content_types defaults to ['text'])
@bot.message_handler(func=lambda message: True)
def echo_message(message):
    bot.reply_to(message, message.text)


bot.infinity_polling()