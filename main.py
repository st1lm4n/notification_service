from core.notifications import NotificationService


def main():
    service = NotificationService()

    # Тестовые данные
    test_cases = [
        {"recipient": "user@example.com", "message": "Тестовое уведомление", "channel": "email"},
        {"recipient": "+79161234567", "message": "Тестовое SMS", "channel": "sms"},
        {"recipient": "123456789", "message": "Тестовое Telegram сообщение", "channel": "telegram"},
        {"recipient": "user@example.com", "message": "Сообщение с автоматическим выбором канала"}
    ]

    for i, test in enumerate(test_cases, 1):
        print(f"\n--- Тест #{i} ---")
        print(f"Получатель: {test['recipient']}")
        print(f"Сообщение: {test['message']}")

        channel = test.get('channel')
        result = service.send_notification(
            recipient=test['recipient'],
            message=test['message'],
            preferred_channel=channel
        )

        print(f"Результат: {result}")


if __name__ == "__main__":
    main()