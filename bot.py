import os
import telebot
from telebot import types

TOKEN = os.environ.get("BOT_TOKEN")
ADMIN_ID = 9193235287
CHANNEL_ID = "@VEX_LOGO"
BOT_USERNAME = "VexEgyptBot"
bot = telebot.TeleBot(TOKEN)
users = {}

@bot.message_handler(commands=['start'])
def start(m):
    if m.chat.type != "private":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("اطلب لوجو 🎨", url=f"https://t.me/{BOT_USERNAME}?start=logo"))
        markup.add(types.InlineKeyboardButton("اطلب بانر 🖼️", url=f"https://t.me/{BOT_USERNAME}?start=banner"))
        markup.add(types.InlineKeyboardButton("اطلب هوية 🪪", url=f"https://t.me/{BOT_USERNAME}?start=identity"))
        bot.reply_to(m, "اهلا بيك في جروب VEX LOGO 🎨\nدوس على الزرار عشان تكمل طلبك في الخاص، عشان طلبك يفضل سري 👇", reply_markup=markup)
        return
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("اطلب بانر", "اطلب لوجو")
    markup.add("اطلب هوية", "اطلب الاسعار")
    bot.reply_to(m, "اهلا بيك في VEX LOGO 🎨\nاختار من الزراير تحت:", reply_markup=markup)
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
    if m.chat.type != "private":
        markup = types.InlineKeyboardMarkup()
        markup.add(types.InlineKeyboardButton("كمل طلبك في الخاص 👇", url=f"https://t.me/{BOT_USERNAME}?start=order"))
        bot.reply_to(m, "عشان طلبك يفضل سري، كمله في الخاص 👇", reply_markup=markup)
        return
    users[m.from_user.id] = {"step": "name", "type": m.text}
    bot.reply_to(m, "تمام ✅\n1- اسم البراند / المطعم ايه؟")

@bot.message_handler(func=lambda m: True)
def auto(m):
    if m.text and m.text.startswith("/"):
        return
    if m.chat.type != "private":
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
    bot.reply_to(m, "دوس على زرار من الزراير تحت 👇")

bot.infinity_polling()
