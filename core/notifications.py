from providers.email import EmailProvider
from providers.sms import SMSProvider
from providers.telegram import TelegramProvider
from config import FALLBACK_ORDER


class NotificationService:
    def __init__(self):
        self.providers = {
            'email': EmailProvider(),
            'sms': SMSProvider(),
            'telegram': TelegramProvider()
        }

    def send_notification(self, recipient: str, message: str, preferred_channel: str = None) -> dict:
        """Отправка уведомления с fallback механизмом"""

        result = {
            'success': False,
            'channel_used': None,
            'errors': []
        }

        # Определяем порядок отправки
        channels_to_try = [preferred_channel] if preferred_channel else FALLBACK_ORDER

        for channel_name in channels_to_try:
            if channel_name not in self.providers:
                continue

            provider = self.providers[channel_name]
            print(f"Попытка отправки через {channel_name}...")

            try:
                if provider.send(recipient, message):
                    result['success'] = True
                    result['channel_used'] = channel_name
                    print(f"Уведомление успешно отправлено через {channel_name}")
                    break
                else:
                    error_msg = f"Провайдер {channel_name} не смог отправить сообщение"
                    result['errors'].append(error_msg)
                    print(error_msg)

            except Exception as e:
                error_msg = f"Ошибка в провайдере {channel_name}: {str(e)}"
                result['errors'].append(error_msg)
                print(error_msg)

        if not result['success']:
            print("Все каналы доставки недоступны")

        return result