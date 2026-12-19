import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 9193235287

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("اطلب بانر 🎨", "اطلب لوجو")
    markup.add("اطلب هوية 🪪")
    bot.reply_to(m, "👋 اهلا بيك في VEX LOGO\nاختار من الازرار تحت")

@bot.message_handler(commands=['reply'])
def reply_admin(m):
    if m.from_user.id != ADMIN_ID:
        return
    try:
        parts = m.text.split(maxsplit=2)
        uid = int(parts[1])
        txt = parts[2]
        bot.send_message(uid, txt)
        bot.reply_to(m, "تم ✅")
    except Exception as e:
        bot.reply_to(m, f"خطأ: {e}")

@bot.message_handler(func=lambda m: m.text in ["اطلب هوية 🪪", "اطلب لوجو", "اطلب بانر 🎨"])
def buttons(m):
    bot.reply_to(m, "اكتب طلبك هنا، الاسم + اي تفاصيل، وهرد عليك")

@bot.message_handler(func=lambda m: True)
def auto(m):
    if m.text and m.text.startswith("/"):
        return
    if m.from_user.id == ADMIN_ID:
        bot.send_message(ADMIN_ID, f"طلب جديد منك (تجربة):\n{m.text}")
        bot.reply_to(m, "تم ارسال طلبك ✅")
        return
    bot.send_message(ADMIN_ID, f"طلب جديد من {m.from_user.id}:\n{m.text}")
    bot.reply_to(m, "تم ارسال طلبك ✅")

bot.infinity_polling()
