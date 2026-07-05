import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

TOKEN = os.getenv("8685214641:AAHSwkuwMPGEK840Jc5PgDdbnyLeD67MnS0")

ITEMS = [
    "🎒 Рюкзак",
    "📄 Справка",
    "🛏 Спальный мешок",
    "🟩 Коврик",
    "🌧 Дождевик",
    "🔦 Фонарик",
    "🔋 Батарейки",
    "💧 Вода",
    "🧥 Куртка",
    "👕 Футболки",
    "👖 Штаны",
    "🧦 Носки",
    "🩲 Трусы",
]

user_data = {}

def get_keyboard(user_id):
    state = user_data.setdefault(user_id, [False] * len(ITEMS))

    keyboard = []
    for i, item in enumerate(ITEMS):
        icon = "✅" if state[i] else "⬜"
        keyboard.append([
            InlineKeyboardButton(f"{icon} {item}", callback_data=str(i))
        ])

    keyboard.append([
        InlineKeyboardButton("🔄 Сбросить", callback_data="reset")
    ])

    return InlineKeyboardMarkup(keyboard)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    await update.message.reply_text(
        "📋 Твой список:",
        reply_markup=get_keyboard(user_id)
    )


async def click(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id

    if query.data == "reset":
        user_data[user_id] = [False] * len(ITEMS)
    else:
        i = int(query.data)
        user_data.setdefault(user_id, [False] * len(ITEMS))
        user_data[user_id][i] = not user_data[user_id][i]

    await query.edit_message_reply_markup(reply_markup=get_keyboard(user_id))


def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(click))

    print("Bot started")
    app.run_polling()


if __name__ == "__main__":
    main()
