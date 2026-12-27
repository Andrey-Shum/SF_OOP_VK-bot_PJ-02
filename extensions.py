
import json
from decimal import Decimal, InvalidOperation

import requests
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.utils import get_random_id

from config import GROUP_ID, TOKEN


class APIException(Exception):
    """Исключение для ошибок при обработке запросов пользователя."""
    pass


class CurrencyConverter:
    """Класс для получения курсов и конвертации валют."""

    # Названия валют, которые понимает бот, и их международные коды.
    currencies = {
        "евро": "EUR",
        "доллар": "USD",
        "рубль": "RUB"
    }

    @staticmethod
    def get_price(base, quote, amount):
        """
        Получает курс валют и рассчитывает сумму конвертации.

        base — исходная валюта.
        quote — валюта, в которую выполняется перевод.
        amount — сумма для конвертации.
        """

        # Приводим названия валют к единому формату.
        base = base.strip().lower()
        quote = quote.strip().lower()

        # Проверяем наличие исходной валюты.
        if base not in CurrencyConverter.currencies:
            raise APIException(
                f"Не удалось обработать валюту {base}."
            )

        # Проверяем наличие валюты, в которую выполняется перевод.
        if quote not in CurrencyConverter.currencies:
            raise APIException(
                f"Не удалось обработать валюту {quote}."
            )

        # Запрещаем конвертацию валюты в саму себя.
        if base == quote:
            raise APIException(
                "Нельзя переводить одинаковые валюты."
            )

        # Преобразуем сумму в Decimal для точных вычислений.
        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError):
            raise APIException(
                f"Не удалось обработать количество {amount}."
            )

        # Проверяем, что сумма является конечным положительным числом.
        if not amount.is_finite() or amount <= 0:
            raise APIException(
                "Количество должно быть положительным числом."
            )

        # Получаем международные коды валют.
        base_ticker = CurrencyConverter.currencies[base]
        quote_ticker = CurrencyConverter.currencies[quote]

        # Формируем адрес API для получения курса исходной валюты.
        url = (
            "https://api.exchangerate-api.com/v4/latest/"
            f"{base_ticker}"
        )

        try:
            # Отправляем запрос к сервису курсов валют.
            response = requests.get(url, timeout=10)
            response.raise_for_status()

            # Преобразуем полученный JSON-ответ в словарь Python.
            data = json.loads(response.text)

            # Получаем курс нужной валюты.
            rate = Decimal(str(data["rates"][quote_ticker]))

        except requests.RequestException:
            raise APIException(
                "Не удалось получить данные от сервиса курсов валют."
            )

        except (json.JSONDecodeError, KeyError, TypeError, InvalidOperation):
            raise APIException(
                "Не удалось обработать ответ сервиса курсов валют."
            )

        # Рассчитываем итоговую сумму.
        total = rate * amount

        return float(total)


class VKBot:
    """Класс для взаимодействия с пользователями VK."""

    def __init__(self):
        # Проверяем наличие токена перед подключением к VK.
        if not TOKEN:
            raise ValueError(
                "Токен VK не найден. Добавьте VK_TOKEN в файл .env."
            )

        # Создаём сессию VK API.
        self.vk_session = vk_api.VkApi(token=TOKEN)

        # Подключаем Long Poll для получения новых сообщений.
        self.long_poll = VkBotLongPoll(
            self.vk_session,
            GROUP_ID
        )

        # Получаем объект для отправки сообщений через VK API.
        self.api = self.vk_session.get_api()

    def send_message(self, peer_id, message):
        """Отправляет сообщение пользователю или в беседу VK."""

        self.api.messages.send(
            peer_id=peer_id,
            message=message,
            random_id=get_random_id()
        )

    @staticmethod
    def get_help():
        """Возвращает инструкцию по использованию бота."""

        return (
            "Привет! Я бот для конвертации валют.\n\n"
            "Доступные команды:\n"
            "/start — начать работу\n"
            "/help — помощь\n"
            "/values — список валют\n\n"
            "Для конвертации отправьте сообщение в формате:\n"
            "евро доллар 100\n\n"
            "Где первое значение — исходная валюта,\n"
            "второе — валюта для конвертации,\n"
            "третье — сумма."
        )

    @staticmethod
    def get_values():
        """Возвращает список валют, доступных для конвертации."""

        currencies = "\n".join(
            f"• {currency}"
            for currency in CurrencyConverter.currencies
        )

        return f"Доступные валюты:\n{currencies}"

    @staticmethod
    def convert_currency(text):
        """
        Разбирает сообщение пользователя и выполняет конвертацию.

        Ожидаемый формат: евро доллар 100.
        """

        # Разделяем сообщение на три части.
        values = text.split()

        # Проверяем правильность формата запроса.
        if len(values) != 3:
            raise APIException(
                "Неверный формат запроса.\n"
                "Используйте: евро доллар 100"
            )

        base, quote, amount = values

        # Разрешаем ввод дробной суммы через запятую.
        amount = amount.replace(",", ".")

        # Получаем результат конвертации.
        result = CurrencyConverter.get_price(
            base,
            quote,
            amount
        )

        # Формируем ответ с двумя знаками после запятой.
        return (
            f"{amount} {base} = "
            f"{result:.2f} {quote}"
        )

    def handle_message(self, text):
        """Определяет команду пользователя и формирует ответ."""

        # Удаляем лишние пробелы по краям сообщения.
        text = text.strip()

        # Проверяем, не отправил ли пользователь пустое сообщение.
        if not text:
            return "Пожалуйста, отправьте сообщение."

        command = text.lower()

        # Обрабатываем команду начала работы.
        if command == "/start":
            return (
                "Добро пожаловать! Я бот для конвертации валют.\n\n"
                "Отправьте /help, чтобы узнать, как мной пользоваться."
            )

        # Обрабатываем команду помощи.
        if command == "/help":
            return self.get_help()

        # Обрабатываем команду получения списка валют.
        if command == "/values":
            return self.get_values()

        # Если это не команда, пробуем выполнить конвертацию.
        try:
            return self.convert_currency(text)

        except APIException as error:
            # Возвращаем пользователю понятное сообщение об ошибке.
            return f"Ошибка: {error}"

        except Exception as error:
            # Неожиданные ошибки записываем в терминал.
            print(
                "Ошибка при обработке запроса: "
                f"{type(error).__name__}: {error}"
            )

            return (
                "Не удалось обработать запрос. "
                f"Тип ошибки: {type(error).__name__}."
            )

    def listen(self):
        """Запускает прослушивание новых сообщений сообщества VK."""

        print("VK-бот запущен. Ожидание сообщений...")

        # Получаем события от Long Poll.
        for event in self.long_poll.listen():

            # Обрабатываем только новые сообщения.
            if event.type == VkBotEventType.MESSAGE_NEW:
                try:
                    # Получаем текст сообщения и ID диалога.
                    message = event.obj.message
                    peer_id = message["peer_id"]
                    text = message.get("text", "")

                    print(f"Получено сообщение: {text}")

                    # Формируем ответ на сообщение пользователя.
                    response = self.handle_message(text)

                    # Отправляем ответ через VK API.
                    self.send_message(peer_id, response)

                except Exception as error:
                    # Записываем ошибки обработки событий в терминал.
                    print(
                        "Ошибка при обработке входящего сообщения: "
                        f"{type(error).__name__}: {error}"
                    )
