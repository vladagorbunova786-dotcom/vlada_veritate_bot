import os
from dotenv import load_dotenv

# Загружаем токен из .env файла
load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("Токен не найден! Проверь файл .env")

# ID администратора (пока не нужно)
ADMIN_ID = None

# Твои ссылки
REGISTRATION_LINK = "https://veritate.store/l/g2VXv4"
CHANNEL_LINK = "https://t.me/veritatespb" 
BOT_USERNAME = "Vlada_manager_bot" 
YOUR_CONTACT = "@vl787878" 
START_CHANNEL_LINK = "https://t.me/+bRwFDvr_bpViNGEy"
REWIEWS_LINK = "https://t.me/otziviveritate"

# ID картинок
PHOTO_REG = "AgACAgIAAxkBAAMZaZ19C52XfKdruymSh3nsMzbNWM0AAgYWaxvl7_BIuK2D8mq1FioBAAMCAAN5AAM6BA"
PHOTO_START = "AgACAgIAAxkBAAMdaZ19Er7SLGKHi9jeUb-zVMu_euMAAgsWaxvl7_BINsQORB3T4DcBAAMCAAN5AAM6BA"
PHOTO_PROMO = "AgACAgIAAxkBAAMpaZ1-MW7T1CZkJJ_yU3kRF_bzv3IAAiAWaxvl7_BIgS3V0FGSEs8BAAMCAAN5AAM6BA"
