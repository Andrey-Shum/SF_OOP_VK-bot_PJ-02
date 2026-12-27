from config import TOKEN


def main():
    if not TOKEN:
        print(
            "Токен VK не найден. "
            "Добавьте VK_TOKEN в файл .env."
        )
        return

    print("Конфигурация загружена.")
    print("Проект готов к подключению VK-бота.")


if __name__ == "__main__":
    main()
