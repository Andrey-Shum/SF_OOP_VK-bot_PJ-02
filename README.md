# VK Currency Bot

VK Currency Bot — бот сообщества ВКонтакте для конвертации валют.
Бот получает актуальные курсы через ExchangeRate API.

## Возможности

- Конвертация евро, доллара и российского рубля.
- Поддержка целых и дробных сумм.
- Команды /start, /help и /values.
- Проверка пользовательских запросов.
- Обработка ошибок API.
- Получение сообщений через VK Bots Long Poll API.

## Используемые технологии

- Python 3
- vk_api
- requests
- python-dotenv
- ExchangeRate API

## Структура проекта

```text
SF_OOP_VK-bot_PJ-02/
├── .env.example
├── .gitignore
├── config.py
├── extensions.py
├── main.py
├── README.md
├── requirements.txt
└── vk_bot.py
```

## Установка и запуск

### 1. Клонирование проекта

```bash
git clone https://github.com/Andrey-Shum/SF_OOP_VK-bot_PJ-02.git
cd SF_OOP_VK-bot_PJ-02
```

### 2. Создание виртуального окружения

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Установка зависимостей

```bash
python -m pip install -r requirements.txt
```

### 4. Настройка сообщества ВКонтакте

1. Создайте сообщество ВКонтакте.
2. Включите сообщения сообщества.
3. Откройте настройки работы с API.
4. Включите Bots Long Poll API.
5. Активируйте событие «Входящие сообщения».
6. Создайте токен доступа сообщества с правами для работы с сообщениями.

### 5. Настройка токена

Создайте в корне проекта файл `.env` на основе `.env.example`.

Укажите в нём токен сообщества:

```env
VK_TOKEN=your_vk_group_token
```

Идентификатор сообщества указывается в `config.py` в переменной `GROUP_ID`.

Не публикуйте файл `.env` и не передавайте токен третьим лицам.

### 6. Запуск бота

```bash
python main.py
```

После запуска бот ожидает входящие сообщения сообщества.

Для остановки нажмите `Ctrl+C`.

## Команды бота

| Команда | Описание |
|---|---|
| `/start` | Начало работы с ботом |
| `/help` | Инструкция по использованию |
| `/values` | Список доступных валют |

## Конвертация валют

Отправьте сообщение в формате:

```text
евро доллар 100
```

Первое значение — исходная валюта, второе — валюта для конвертации, третье — сумма.

Доступные валюты:

- `евро`
- `доллар`
- `рубль`

Примеры запросов:

```text
евро доллар 100
доллар рубль 50
рубль евро 1000
евро доллар 10.5
евро доллар 10,5
```

Бот возвращает результат конвертации с точностью до двух знаков после запятой.

## Обработка ошибок

Бот проверяет пользовательские запросы и обрабатывает следующие ситуации:

- неизвестная валюта;
- неправильный формат сообщения;
- нечисловая сумма;
- нулевая или отрицательная сумма;
- попытка конвертации одинаковых валют;
- ошибки получения и обработки ответа внешнего API.

Непредвиденные ошибки обработки запроса перехватываются и регистрируются в консоли.

## Безопасность

Файл `.env` содержит секретный токен сообщества и исключён из Git с помощью `.gitignore`.

Для настройки проекта предоставлен файл `.env.example`, не содержащий действительных секретных данных.

---

# VK Currency Bot (English)

VK Currency Bot is a VK community bot for currency conversion. It retrieves exchange rates through the ExchangeRate API and converts currencies according to user requests.

## Features

- Conversion between euros, US dollars and Russian rubles.
- Support for integer and decimal amounts.
- `/start`, `/help` and `/values` commands.
- User input validation.
- API error handling.
- Message processing through the VK Bots Long Poll API.

## Technologies

- Python 3
- vk_api
- requests
- python-dotenv
- ExchangeRate API

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Andrey-Shum/SF_OOP_VK-bot_PJ-02.git
cd SF_OOP_VK-bot_PJ-02
```

### 2. Create a virtual environment

Linux / macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows:

```bash
python -m venv .venv
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the VK community

1. Create a VK community.
2. Enable community messages.
3. Open the API settings.
4. Enable Bots Long Poll API.
5. Enable the Incoming Messages event.
6. Create a community access token with message permissions.

### 5. Configure the access token

Create a `.env` file in the project root using `.env.example` as a template.

Add your community token:

```env
VK_TOKEN=your_vk_group_token
```

The community ID is configured in `config.py` using the `GROUP_ID` variable.

Never publish your `.env` file or share your access token.

### 6. Run the bot

```bash
python main.py
```

The bot will start waiting for incoming community messages.

Press `Ctrl+C` to stop it.

## Bot Commands

| Command | Description |
|---|---|
| `/start` | Start interacting with the bot |
| `/help` | Display usage instructions |
| `/values` | Display supported currencies |

## Currency Conversion

Send a message using the following format:

```text
евро доллар 100
```

The bot currently accepts currency names in Russian:

- `евро` — euro
- `доллар` — US dollar
- `рубль` — Russian ruble

Examples:

```text
евро доллар 100
доллар рубль 50
рубль евро 1000
евро доллар 10.5
евро доллар 10,5
```

The conversion result is displayed with two decimal places.

## Error Handling

The bot validates user input and handles:

- Unsupported currencies.
- Incorrect message formats.
- Invalid numeric values.
- Zero or negative amounts.
- Attempts to convert the same currency.
- Errors while retrieving or processing external API responses.

Unexpected request-processing errors are caught and logged in the console.

## Security

The `.env` file contains the community access token and is excluded from Git through `.gitignore`.

The `.env.example` file is provided as a configuration template and contains no real credentials.
