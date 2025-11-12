from .base import NotificationProvider
import requests
from config import SMS_CONFIG

class SMSProvider(NotificationProvider):
    def send(self, recipient: str, message: str) -> bool:
        try:
            # Имитация отправки через SMS API
            print(f"Отправка SMS на {recipient}: {message}")
            # response = requests.post(
            #     SMS_CONFIG['api_url'],
            #     json={
            #         'phone': recipient,
            #         'text': message,
            #         'key': SMS_CONFIG['api_key']
            #     }
            # )
            # return response.status_code == 200
            return False  # Для демонстрации имитируем сбой
        except Exception:
            return False

    @property
    def name(self):
        return "sms"