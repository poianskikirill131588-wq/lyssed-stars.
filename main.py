import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

TOKEN = "ВСТАВЬ_СВОЙ_ТОКЕН_ПОЗЖЕ"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    keyboard = InlineKeyboardMarkup(row_width=2)

    keyboard.add(
        InlineKeyboardButton("⭐ Купить Stars", callback_data="stars"),
        InlineKeyboardButton("💎 TON", callback_data="ton"),
        InlineKeyboardButton("🎁 Gifts", callback_data="gifts"),
        InlineKeyboardButton("📦 Мои заказы", callback_data="orders"),
        InlineKeyboardButton("💬 Поддержка", callback_data="support")
    )

    bot.send_message(
        message.chat.id,
        "⭐ Добро пожаловать в Lyssed Stars!\n\nВыберите раздел:",
        reply_markup=keyboard
    )

@bot.callback_query_handler(func=lambda call: True)
def buttons(call):
    messages = {
        "stars": "⭐ Раздел Telegram Stars скоро откроется!",
        "ton": "💎 Раздел TON скоро откроется!",
        "gifts": "🎁 Раздел подарков скоро откроется!",
        "orders": "📦 У вас пока нет заказов.",
        "support": "💬 Поддержка скоро откроется."
    }

    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, messages.get(call.data, "Неизвестная команда"))

bot.infinity_polling()
