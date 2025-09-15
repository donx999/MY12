import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton

# Bot tokeningiz
TOKEN = "8391309835:AAEpzJS9M3aJCxffYCIwQs4EIeKCzTzOmwM"

bot = telebot.TeleBot(TOKEN)

# Start komandasi
@bot.message_handler(commands=['start'])
def start(message):
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = KeyboardButton("5-sinf testlari")
    btn2 = KeyboardButton("6-sinf testlari")
    btn3 = KeyboardButton("7-sinf testlari")
    markup.add(btn1, btn2, btn3)

    bot.send_message(
        message.chat.id,
        "👋 Assalomu alaykum!\n\n"
        "Angor tumanidagi 9-maktab test bazasiga xush kelibsiz 📚\n"
        "Pastdagi menyudan sinfni tanlang:",
        reply_markup=markup
    )

# Oddiy xabarlarni qayta ishlash
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text == "5-sinf testlari":
        bot.send_message(message.chat.id, "📘 5-sinf testlari hali qo‘shilmagan.")
    elif message.text == "6-sinf testlari":
        bot.send_message(message.chat.id, "📗 6-sinf testlari hali qo‘shilmagan.")
    elif message.text == "7-sinf testlari":
        bot.send_message(message.chat.id, "📕 7-sinf testlari hali qo‘shilmagan.")
    else:
        bot.send_message(message.chat.id, "Iltimos, menyudan tanlang 👆")

# Botni doimiy ishlatish
bot.polling(none_stop=True)
