import os
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 9193235287
CHANNEL_ID = "@VEX_LOGO"
bot = telebot.TeleBot(TOKEN)
users = {}

@bot.message_handler(commands=['start'])
def start(m):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("اطلب بانر", "اطلب لوجو")
    markup.add("اطلب هوية", "اطلب الاسعار")
    bot.reply_to(m, "اهلا بيك في VEX LOGO 🎨\nاختار من الزراير تحت:", reply_markup=markup)

@bot.message_handler(commands=['post'])
def post(m):
    if m.from_user.id != ADMIN_ID:
        return
    bot.reply_to(m, "ابعت الصورة اللي عايز تنشرها في القناة، واكتب معاها الكلام 👇")
    users[m.from_user.id] = {"step": "post"}

@bot.message_handler(content_types=['photo'])
def handle_photo(m):
    uid = m.from_user.id
    if uid == ADMIN_ID and users.get(uid, {}).get("step") == "post":
        caption = m.caption or "شغل جديد من VEX 🔥\nللطلب كلم البوت 👇"
        bot.send_photo(CHANNEL_ID, m.photo[-1].file_id, caption=caption)
        bot.reply_to(m, "اتنشر في القناة ✅")
        users[uid] = {"step": None}
        return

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
