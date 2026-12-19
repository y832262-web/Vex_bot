import os
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 123456789
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("اطلب بانر", "اطلب لوجو")
    markup.add("اطلب هوية", "اطلب الاسعار")
    bot.reply_to(m, "اهلا بيك في VEX LOGO 🎨\nاختار من الزراير تحت:", reply_markup=markup)

@bot.message_handler(func=lambda m: m.text and "سعار" in m.text)
def prices(m):
    bot.reply_to(m, "💰 الاسعار:\n\n- لوجو: 500 جنيه\n- بانر: 200 جنيه\n- هوية كاملة: 1500 جنيه\n\nللطلب دوس على زرار اطلب")

@bot.message_handler(func=lambda m: m.text and "اطلب" in m.text)
def order(m):
    bot.reply_to(m, "تمام ✅\nابعتلي تفاصيل طلبك: الاسم واللون والفكرة، وهنرد عليك.")
    try:
        bot.send_message(ADMIN_ID, f"طلب جديد من {m.from_user.first_name}:\n{m.text}")
    except Exception as e:
        pass

@bot.message_handler(func=lambda m: True)
def auto(m):
    bot.reply_to(m, "دوس على زرار من الزراير تحت 👇")

bot.infinity_polling()
