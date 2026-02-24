import os

# Читаем токен из переменных окружения (так работает на Railway)
BOT_TOKEN = os.getenv("BOT_TOKEN")

if not BOT_TOKEN:
    raise ValueError("Токен не найден! Добавь BOT_TOKEN в Variables на Railway")

# Твои ссылки
REGISTRATION_LINK = "https://veritate.store/l/g2VXv4"
CHANNEL_LINK = "https://t.me/veritatespb"
START_CHANNEL_LINK = "https://t.me/veritatespb"  # Или отдельный канал
BOT_USERNAME = "Vlada_manager_bot"
YOUR_CONTACT = "@vl787878"
REVIEWS_LINK = "https://t.me/tvoy_kanal_s_otzyvami"  # Замени на свой

# ID картинок
PHOTO_REG = "AgACAgIAAxkBAAMZaZ19C52XfKdruymSh3nsMzbNWM0AAgYWaxvl7_BIuK2D8mq1FioBAAMCAAN5AAM6BA"
PHOTO_START = "AgACAgIAAxkBAAMdaZ19Er7SLGKHi9jeUb-zVMu_euMAAgsWaxvl7_BINsQORB3T4DcBAAMCAAN5AAM6BA"
PHOTO_PROMO = "AgACAgIAAxkBAAMpaZ1-MW7T1CZkJJ_yU3kRF_bzv3IAAiAWaxvl7_BIgS3V0FGSEs8BAAMCAAN5AAM6BA"
