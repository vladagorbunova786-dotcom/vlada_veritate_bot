import os
import sys
import asyncio
import logging

print("=" * 50)
print("🚀 ДИАГНОСТИКА ЗАПУСКА")
print("=" * 50)

# Проверяем переменные окружения
print("\n📁 Переменные окружения:")
print(f"BOT_TOKEN = {os.getenv('BOT_TOKEN', '❌ НЕ НАЙДЕН')}")
print(f"BOT_TOKEN (через os.environ) = {os.environ.get('BOT_TOKEN', '❌ НЕ НАЙДЕН')}")

token = os.getenv("BOT_TOKEN")

if not token:
    print("\n❌ КРИТИЧЕСКАЯ ОШИБКА: Токен не найден!")
    print("Проверь Variables в Railway. Имя должно быть точно BOT_TOKEN")
    sys.exit(1)

print(f"\n✅ Токен найден: {token[:10]}... (первые 10 символов)")

try:
    from aiogram import Bot, Dispatcher
    from aiogram.types import Message
    from aiogram.filters import Command
    print("✅ Библиотека aiogram импортирована")
except Exception as e:
    print(f"❌ Ошибка импорта aiogram: {e}")
    sys.exit(1)

# Создаём очень простого бота для теста
print("\n🔄 Создаём бота...")

try:
    bot = Bot(token=token)
    dp = Dispatcher()
    print("✅ Бот создан")
except Exception as e:
    print(f"❌ Ошибка при создании бота: {e}")
    sys.exit(1)

@dp.message(Command("start"))
async def start_cmd(message: Message):
    await message.answer("✅ Бот работает!")

async def main():
    print("\n🔄 Запускаем polling...")
    try:
        await dp.start_polling(bot)
    except Exception as e:
        print(f"\n❌ Ошибка при запуске: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(main())
