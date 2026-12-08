
import logging
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes
)

TOKEN = "9289763291:AAHQAMOHCYE3_e_7Uf1LBQtLwuglS1g6XbE"

GROUP_LINK = "https://t.me/ССЫЛКА_НА_ГРУППУ"
SUPPORT_LINK = "https://t.me/ССЫЛКА_НА_ПОДДЕРЖКУ"

PHOTO = "https://i.imgur.com/ЗАМЕНИТЬ_ФОТО.jpg"

WELCOME_TEXT = (
    "Здравствуйте!\n\n"
    "Я являюсь официальным переходником "
    "группы «НАЗВАНИЕ ГРУППЫ».\n\n"
    "Рад приветствовать вас! Выберите нужный раздел ниже."
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [
            InlineKeyboardButton(
                "Ссылка на группу",
                callback_data="group"
            ),
            InlineKeyboardButton(
                "Техподдержка",
                url=SUPPORT_LINK
            )
        ]
    ]

    await update.message.reply_photo(
        photo=PHOTO,
        caption=WELCOME_TEXT,
        reply_markup=InlineKeyboardMarkup(keyboard)
    )


async def button_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    query = update.callback_query
    await query.answer()

    if query.data == "group":
        await query.message.reply_text(
            f"Ссылка на нашу группу:\n{GROUP_LINK}"
        )


def main():
    logging.basicConfig(level=logging.INFO)

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Бот запущен!")

    app.run_polling()


if __name__ == "__main__":
    main()
  
