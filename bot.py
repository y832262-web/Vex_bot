import os, telebot
from flask import Flask
from threading import Thread

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 9193235287
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is running"

Thread(target=lambda: app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000))), daemon=True).start()

@bot.message_handler(commands=['start'])
def start(m):
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton("🖼️ اطلب لوجو", callback_data="logo"))
    markup.add(telebot.types.InlineKeyboardButton("💬 اطلب بانر", callback_data="banner"))
    markup.add(telebot.types.InlineKeyboardButton("🎨 اطلب هوية", callback_data="identity"))
    bot.reply_to(m, "👋 أهلاً بيك...\nاختر من الأزرار تحت 👇", reply_markup=markup)

@bot.callback_query_handler(func=lambda c: True)
def cb(c):
    bot.send_message(c.message.chat.id, "تمام ✅ ابعت طلبك هنا، نوع الشغل + الاسم + اي تفاصيل، وهرد عليك.")

@bot.message_handler(commands=['reply'])
def reply_admin(m):
    if m.from_user.id != ADMIN_ID:
        return
    try:
        parts = m.text.split(maxsplit=2)
        uid = int(parts[1])
        txt = parts[2]
        bot.send_message(uid, txt)
        bot.reply_to(m, "تم")
    except Exception as e:
        bot.reply_to(m, f"خطأ: {e}")

@bot.message_handler(func=lambda m: not (m.text and m.text.startswith('/')))
def auto(m):
    if m.from_user.id == ADMIN_ID:
        return
    txt = m.text or m.caption or "[ميديا]"
    bot.send_message(ADMIN_ID, f"🆕 رسالة جديدة من @{m.from_user.username or 'بدون'}\n🆔 ID: {m.from_user.id}\n💬 {txt}")
    bot.reply_to(m, "تم ارسال طلبك ✅ وهرد عليك في اقرب وقت")

bot.polling(none_stop=True)
