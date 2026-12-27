import json
from decimal import Decimal, InvalidOperation

import requests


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
