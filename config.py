
import os

from dotenv import load_dotenv


# Загружаем переменные окружения из файла .env.
load_dotenv()

# Получаем токен сообщества VK.
# Сам токен хранится в .env и не попадает в Git.
TOKEN = os.getenv("VK_TOKEN")

# ID сообщества VK, от имени которого работает бот.
GROUP_ID = 244587853
