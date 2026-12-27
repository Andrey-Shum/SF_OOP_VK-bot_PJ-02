from config import TOKEN
from vk_bot import VKBot


def main():
    if not TOKEN:
        print(
            "Токен VK не найден. "
            "Добавьте VK_TOKEN в файл .env."
        )
        return

    try:
        bot = VKBot()
        bot.listen()

    except KeyboardInterrupt:
        print("\nРабота бота остановлена.")

    except Exception as error:
        print(f"Ошибка при работе бота: {error}")


if __name__ == "__main__":
    main()
