
from config import TOKEN
from vk_bot import VKBot


def main():
    """Проверяет настройки и запускает VK-бота."""

    # Проверяем, что токен сообщества загружен.
    if not TOKEN:
        print(
            "Токен VK не найден. "
            "Добавьте VK_TOKEN в файл .env."
        )
        return

    try:
        # Создаём экземпляр бота.
        bot = VKBot()

        # Запускаем прослушивание сообщений.
        bot.listen()

    except KeyboardInterrupt:
        # Корректно завершаем работу при нажатии Ctrl + C.
        print("\nРабота бота остановлена.")

    except Exception as error:
        # Выводим информацию о непредвиденной ошибке.
        print(f"Ошибка при работе бота: {error}")


if __name__ == "__main__":
    main()

from config import TOKEN
from vk_bot import VKBot


def main():
    """Проверяет настройки и запускает VK-бота."""

    # Проверяем, что токен сообщества загружен.
    if not TOKEN:
        print(
            "Токен VK не найден. "
            "Добавьте VK_TOKEN в файл .env."
        )
        return

    try:
        # Создаём экземпляр бота.
        bot = VKBot()

        # Запускаем прослушивание сообщений.
        bot.listen()

    except KeyboardInterrupt:
        # Корректно завершаем работу при нажатии Ctrl + C.
        print("\nРабота бота остановлена.")

    except Exception as error:
        # Выводим информацию о непредвиденной ошибке.
        print(f"Ошибка при работе бота: {error}")


if __name__ == "__main__":
    main()
