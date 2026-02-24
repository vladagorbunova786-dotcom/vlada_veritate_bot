from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

import texts
import config
from keyboards.keyboards import main_menu

router = Router()

def create_link_button(text: str, url: str) -> InlineKeyboardMarkup:
    """Создаёт красивую кнопку-ссылку"""
    keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=text, url=url)]
        ]
    )
    return keyboard

# ===== СТАРТ =====
@router.message(Command("start"))
async def cmd_start(message: Message):
    try:
        await message.answer_photo(
            photo=config.PHOTO_START,
            caption=texts.START_TEXT,
            reply_markup=main_menu
        )
    except:
        await message.answer(texts.START_TEXT, reply_markup=main_menu)

# ===== РЕГИСТРАЦИЯ =====
@router.message(F.text == "🔗 Регистрация по ссылке")
async def handle_registration(message: Message):
    # Кнопка для перехода по ссылке
    keyboard = create_link_button("🔗 Перейти к регистрации", config.REGISTRATION_LINK)
    
    # Текст с ссылкой
    reg_text = f"🔗 **Регистрация в Veritate**\n\nПереходи по ссылке ниже и регистрируйся:\n{config.REGISTRATION_LINK}"
    
    try:
        await message.answer_photo(
            photo=config.PHOTO_REG,
            caption=reg_text,
            reply_markup=keyboard
        )
    except:
        await message.answer(reg_text, reply_markup=keyboard)

# ===== ПЕРЕЙТИ В КАНАЛ =====
@router.message(F.text == "📢 Перейти в Telegram-канал")
async def handle_channel(message: Message):
    keyboard = create_link_button("📢 Перейти в канал", config.CHANNEL_LINK)
    await message.answer(
        f"📢 **Наш канал**\n\nПодписывайся, чтобы быть в курсе новостей и акций:\n{config.CHANNEL_LINK}",
        reply_markup=keyboard
    )

# ===== КАНАЛ С ОТЗЫВАМИ =====
@router.message(F.text == "Отзывы о продукции")
async def handle_channel (message: Message):
    keyboard = create_link_button("Канал с отзывами", config.REWIEWS_LINK)
    await message.answer(
         f"Канал с отзывами о продукции\n{config.REWIEWS_LINK}",
         reply_markup=keyboard
    )
         

# ===== КАНАЛ СТАРТ ДЛЯ НОВИЧКОВ =====
@router.message(F.text == "🚀 Канал старт для новичков")
async def handle_start_channel(message: Message):
    keyboard = create_link_button("🚀 Перейти в канал", config.CHANNEL_LINK)
    await message.answer(
        f"🚀 **Канал для новичков**\n\nВсё самое важное для старта я собрала здесь:разборы ароматов, советы по продажам, ответы на вопросы. \n{config.START_CHANNEL_LINK}",
        reply_markup=keyboard
    )

# ===== ЗАБРАТЬ ПОДАРОК =====
@router.message(F.text == "🎁 Забрать подарок ")
async def handle_book(message: Message):
    user_id = message.from_user.id
    referral_link = f"https://t.me/{config.BOT_USERNAME}?start=invite_{user_id}"
    
    book_text = texts.BOOK_TEXT + f"\n\n🔗 Твоя персональная ссылка для друзей:\n{referral_link}"
    
