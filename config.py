import os
from dotenv import load_dotenv

load_dotenv()

# Настройки провайдеров
EMAIL_CONFIG = {
    'api_key': os.getenv('EMAIL_API_KEY'),
    'sender': os.getenv('EMAIL_SENDER')
}

SMS_CONFIG = {
    'api_url': os.getenv('SMS_API_URL'),
    'api_key': os.getenv('SMS_API_KEY')
}

TELEGRAM_CONFIG = {
    'bot_token': os.getenv('TELEGRAM_BOT_TOKEN')
}

# Порядок fallback каналов
FALLBACK_ORDER = ['telegram', 'email', 'sms']