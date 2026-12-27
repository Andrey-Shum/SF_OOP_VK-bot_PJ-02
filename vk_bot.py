
from extensions import VKBot


if __name__ == "__main__":
    # Создаём экземпляр бота.
    bot = VKBot()

    # Запускаем получение сообщений от сообщества VK.
    bot.listen()
