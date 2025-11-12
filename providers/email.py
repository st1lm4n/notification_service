from .base import NotificationProvider
import requests
from config import EMAIL_CONFIG

class EmailProvider(NotificationProvider):
    def send(self, recipient: str, message: str) -> bool:
        try:
            # Имитация отправки через Email API
            print(f"Отправка email на {recipient}: {message}")
            # response = requests.post(
            #     "https://api.email-service.com/send",
            #     json={
            #         'to': recipient,
            #         'message': message,
            #         'api_key': EMAIL_CONFIG['api_key']
            #     }
            # )
            # return response.status_code == 200
            return True  # Для демонстрации всегда успешно
        except Exception:
            return False

    @property
    def name(self):
        return "email"