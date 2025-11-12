from .base import NotificationProvider
import requests
from config import TELEGRAM_CONFIG

class TelegramProvider(NotificationProvider):
    def send(self, recipient: str, message: str) -> bool:
        try:
            # Имитация отправки через Telegram Bot API
            print(f"Отправка Telegram сообщения {recipient}: {message}")
            # url = f"https://api.telegram.org/bot{TELEGRAM_CONFIG['bot_token']}/sendMessage"
            # response = requests.post(url, json={
            #     'chat_id': recipient,
            #     'text': message
            # })
            # return response.status_code == 200
            return True  # Для демонстрации всегда успешно
        except Exception:
            return False

    @property
    def name(self):
        return "telegram"