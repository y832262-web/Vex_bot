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
    markup.add("اطلب لوجو", "اطلب بانر")
    markup.add("اطلب هوية", "اطلب الاسعار")
    bot.reply_to(m, "اهلا بيك في VEX LOGO 👋\nاختار من تحت")
    users[m.from_user.id] = {"step": None}

@bot.message_handler(commands=['reply'])
def reply_admin(m):
    if m.from_user.id != ADMIN_ID:
        return
    try:
        p = m.text.split(maxsplit=2)
        bot.send_message(int(p[1]), p[2])
        bot.reply_to(m, "تم ✅")
    except Exception as e:
        bot.reply_to(m, f"خطأ: {e}")
        @bot.message_handler(func=lambda m: m.text and "سعار" in m.text)
        def prices(m):
    bot.reply_to(m," الاسعار VEX LOGO\n\nلوجو: 500 ج\nبانر: 200 ج\nهوية كاملة: 1500 ج\n\nللطلب دوس على زرار اطلب 👇")

@bot.message_handler(func=lambda m: m.text and "اطلب" in m.text)
def order(m):
    users[m.from_user.id] = {"step": "name", "type": m.text}
    bot.reply_to(m, "تمام 👌\n1- اسم البراند ايه؟")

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
        bot.reply_to(m, "2- الألوان والستايل ايه؟")
        return
    if step == "colors":
        u["colors"] = m.text
        u["step"] = "details"
        bot.reply_to(m, "3- اي تفاصيل تانية؟ لو مفيش اكتب مفيش")
        return
    if step == "details":
        u["details"] = m.text
        txt = f"طلب جديد 🔥\nالنوع: {u.get('type')}\nالاسم: {u.get('name')}\nالألوان: {u.get('colors')}\nتفاصيل: {u.get('details')}\nالعميل: {uid}"
        bot.send_message(ADMIN_ID, txt)
        bot.reply_to(m, "تم ارسال طلبك ✅ هرد عليك قريب ❤️")
        users[uid] = {"step": None}
        return
    bot.reply_to(m, "دوس على زرار من تحت 👇")

bot.infinity_polling()
