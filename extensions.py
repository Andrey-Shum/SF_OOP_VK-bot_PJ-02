import json
from decimal import Decimal, InvalidOperation

import requests
import vk_api
from vk_api.bot_longpoll import VkBotLongPoll, VkBotEventType
from vk_api.utils import get_random_id

from config import GROUP_ID, TOKEN


class APIException(Exception):
    pass


class CurrencyConverter:
    currencies = {
        "евро": "EUR",
        "доллар": "USD",
        "рубль": "RUB"
    }

    @staticmethod
    def get_price(base, quote, amount):
        base = base.strip().lower()
        quote = quote.strip().lower()

        if base not in CurrencyConverter.currencies:
            raise APIException(
                f"Не удалось обработать валюту {base}."
            )

        if quote not in CurrencyConverter.currencies:
            raise APIException(
                f"Не удалось обработать валюту {quote}."
            )

        if base == quote:
            raise APIException(
                "Нельзя переводить одинаковые валюты."
            )

        try:
            amount = Decimal(str(amount))
        except (InvalidOperation, ValueError):
            raise APIException(
                f"Не удалось обработать количество {amount}."
            )

        if not amount.is_finite() or amount <= 0:
            raise APIException(
                "Количество должно быть положительным числом."
            )

        base_ticker = CurrencyConverter.currencies[base]
        quote_ticker = CurrencyConverter.currencies[quote]

        url = (
            "https://api.exchangerate-api.com/v4/latest/"
            f"{base_ticker}"
        )

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            data = json.loads(response.text)

            rate = Decimal(str(data["rates"][quote_ticker]))

        except requests.RequestException:
            raise APIException(
                "Не удалось получить данные от сервиса курсов валют."
            )

        except (json.JSONDecodeError, KeyError, TypeError, InvalidOperation):
            raise APIException(
                "Не удалось обработать ответ сервиса курсов валют."
            )

        total = rate * amount

        return float(total)


class VKBot:
    def __init__(self):
        if not TOKEN:
            raise ValueError(
                "Токен VK не найден. Добавьте VK_TOKEN в файл .env."
            )

        self.vk_session = vk_api.VkApi(token=TOKEN)
        self.long_poll = VkBotLongPoll(
            self.vk_session,
            GROUP_ID
        )
        self.api = self.vk_session.get_api()

    def send_message(self, peer_id, message):
        self.api.messages.send(
            peer_id=peer_id,
            message=message,
            random_id=get_random_id()
        )

    @staticmethod
    def get_help():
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
        currencies = "\n".join(
            f"• {currency}"
            for currency in CurrencyConverter.currencies
        )

        return f"Доступные валюты:\n{currencies}"

    @staticmethod
    def convert_currency(text):
        values = text.split()

        if len(values) != 3:
            raise APIException(
                "Неверный формат запроса.\n"
                "Используйте: евро доллар 100"
            )

        base, quote, amount = values

        amount = amount.replace(",", ".")

        result = CurrencyConverter.get_price(
            base,
            quote,
            amount
        )

        return (
            f"{amount} {base} = "
            f"{result:.2f} {quote}"
        )

    def handle_message(self, text):
        text = text.strip()

        if not text:
            return "Пожалуйста, отправьте сообщение."

        command = text.lower()

        if command == "/start":
            return (
                "Добро пожаловать! Я бот для конвертации валют.\n\n"
                "Отправьте /help, чтобы узнать, как мной пользоваться."
            )

        if command == "/help":
            return self.get_help()

        if command == "/values":
            return self.get_values()

        try:
            return self.convert_currency(text)

        except APIException as error:
            return f"Ошибка: {error}"

        except Exception as error:
            print(
                "Ошибка при обработке запроса: "
                f"{type(error).__name__}: {error}"
            )
            return (
                "Не удалось обработать запрос. "
                f"Тип ошибки: {type(error).__name__}."
            )

    def listen(self):
        print("VK-бот запущен. Ожидание сообщений...")

        for event in self.long_poll.listen():
            if event.type == VkBotEventType.MESSAGE_NEW:
                try:
                    message = event.obj.message
                    peer_id = message["peer_id"]
                    text = message.get("text", "")

                    print(f"Получено сообщение: {text}")

                    response = self.handle_message(text)

                    self.send_message(peer_id, response)

                except Exception as error:
                    print(
                        "Ошибка при обработке входящего сообщения: "
                        f"{type(error).__name__}: {error}"
                    )

