# AGENTS.md

## Архітектура

Це Python-проєкт для курсу JavaRush Python, який включає навчальні завдання та додаток «Halloween Bot».

- **Основні завдання**: `src/ua/javarush/python/core/levelXX/taskXX/` — кожне завдання містить опис у форматі `.md` та, опціонально, файл `.py` із прикладом коду або рішенням. Рівні 01–21, завдання 01–22.

- **Марафонський додаток**: `src/ua/javarush/python/marathon/halloweenbot/myproject/` — Telegram-бот, що використовує Google Gemini AI для генерації зображень та відео.

**Ключові файли:**
- `bot.py`: Основна логіка бота з обробниками команд.
- `ai.py`: Функції ШІ для генерації зображень та відео за допомогою `google.genai`.
- `util.py`: Утиліти Telegram для відправки повідомлень, фото тощо.

## Робочі процеси

- **Запуск завдань**: `python src/ua/javarush/python/core/level05/task20/task20.py` — виконує скрипт конкретного завдання.

- **Запуск бота**: `cd src/ua/javarush/python/marathon/halloweenbot/myproject; python bot.py` — запускає Telegram-бота. Потребує файл `.env` із ключами `TELEGRAM_TOKEN`, `GOOGLE_API_KEY` тощо.

- **Встановлення залежностей**: `pip install -r requirements.txt` у директорії `myproject` для встановлення необхідних пакетів бота.

- **Налагодження (Debug)**: Використовуй `print`; бот логує помилки через `error_handler` у `util.py`.

## Конвенції (Правила розробки)

- Коментарі в коді — **українською мовою**.
- Використання **асинхронних функцій** для обробників бота.
- Дані користувачів зберігаються в `resources/users/{user_id}/` з резервними копіями, що містять часову мітку (через `rename_with_timestamp`).
- Промпти завантажуються з `resources/prompts/`, повідомлення — з `resources/messages/`.
- Налаштування безпеки дозволяють потенційно небезпечний контент, але **блокують сексуальний контент**.
- Стан сесії керується через глобальний екземпляр `UserSession`.

**Приклади:**
- Створення зображення: `ai_create_image(prompt + text, photo_path)` у функції `create_message`.
- Генерація відео: `ai_video_from_text_and_image(prompt, photo_path, video_path)` займає приблизно 20-40 секунд.

## Залежності

- **Python 3.12**
- Віртуальне середовище: `.venv`
- **Бот**: `google-genai`, `python-telegram-bot`, `pillow` та інші.

Довідка: Див. `requirements.txt` та `.env` для конфігурації.
