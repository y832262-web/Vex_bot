import os
import threading
from flask import Flask
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 9193235287
bot = telebot.TeleBot(TOKEN)

app = Flask(__name__)
@app.route('/')
def home():
    return "Bot is alive!"

def run_flask():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🖼️ اطلب لوجو", "💬 اطلب بانر")
    markup.add("🎨 اطلب هوية")
    bot.reply_to(m, "👋 أهلاً بيك في VEX LOGO\nاختر من الأزرار تحت 👇", reply_markup=markup)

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

@bot.message_handler(func=lambda m: m.text in ["🖼️ اطلب لوجو", "💬 اطلب بانر", "🎨 اطلب هوية"])
def buttons(m):
    bot.reply_to(m, "تمام ✅ ابعت طلبك هنا، نوع الشغل + الاسم + اي تفاصيل، وهرد عليك.")

@bot.message_handler(func=lambda m: True)
def auto(m):
    if m.from_user.id == ADMIN_ID:
        return
    if m.text and m.text.startswith("/"):
        return
    name = m.from_user.first_name or ""
    username = f"@{m.from_user.username}" if m.from_user.username else "بدون يوزر"
    text = f"🆕 رسالة جديدة من {name}\n👤 {username}\n🆔 ID: {m.from_user.id}\n\n📩 {m.text or ''}"
    try:
        if m.content_type == 'text':
            bot.send_message(ADMIN_ID, text)
        elif m.content_type == 'photo':
            bot.send_photo(ADMIN_ID, m.photo[-1].file_id, caption=text)
        elif m.content_type == 'document':
            bot.send_document(ADMIN_ID, m.document.file_id, caption=text)
        elif m.content_type == 'voice':
            bot.send_voice(ADMIN_ID, m.voice.file_id, caption=text)
        else:
            bot.send_message(ADMIN_ID, text)
        bot.reply_to(m, "تم ارسال طلبك ✅ وسيتم الرد عليك قريباً")
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    threading.Thread(target=run_flask, daemon=True).start()
    bot.polling(none_stop=True)
