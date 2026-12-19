import os
import telebot
from telebot import types

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = 9193235287

bot = telebot.TeleBot(TOKEN)
users = {}

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("اطلب بانر 🎨", "اطلب لوجو")
    markup.add("اطلب هوية 🪪", "الأسعار 💰")
    bot.reply_to(m, "👋 اهلا بيك في VEX LOGO\nاختار من الازرار تحت")
    users[m.from_user.id] = {"step": None}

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

@bot.message_handler(func=lambda m: m.text and "الأسعار" in m.text)
def prices(m):
    bot.reply_to(m, "💰 أسعار VEX LOGO\n\n🎨 لوجو: 500 ج\n- 2 مقترح + تعديلين\n\n🖼️ بانر: 200 ج\n- مقاس سوشيال ميديا\n\n🪪 هوية كاملة: 1500 ج\n- لوجو + ألوان + خطوط + كارت\n\nللطـلب دوس على زرار اطلب من تحت 👇")

@bot.message_handler(func=lambda m: m.text and "اطلب" in m.text)
def buttons(m):
    users[m.from_user.id] = {"step": "name", "type": m.text}
    bot.reply_to(m, "تمام 👌\n1️⃣ اسم البراند / المطعم إيه؟")

@bot.message_handler(func=lambda m: True)
def auto(m):
    if m.text and m.text.startswith("/"):
        return
    uid = m.from_user.id
    u = users.get(uid, {"step": None})
    step = u.get("step")

    if step == "name":
        u["name"] = m.text
        u["step"] = "colors"
        bot.reply_to(m,
