from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔗 Регистрация по ссылке")],
        [KeyboardButton(text="📢 Перейти в Telegram-канал")],
        [KeyboardButton(text="🚀 Канал старт для новичков")],
        [KeyboardButton(text="📞 Связь со мной")],
        [KeyboardButton(text="🔥 Текущие акции")],
        [KeyboardButton(text="ℹ️ О компании")],
        [KeyboardButton(text="💰 Как зарабатывают в Veritate")],
        [KeyboardButton(text= "Отзывы о продукции")],
    ],
    resize_keyboard=True
)
