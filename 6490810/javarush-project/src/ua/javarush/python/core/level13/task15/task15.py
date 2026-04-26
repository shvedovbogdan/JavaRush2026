# Читання пошти з POP3-сервера

# Напишіть програму, яка підключається до POP3-сервера, аутентифікується,
# отримує список листів та відображає вміст останнього листа.

# Напишіть тут ваш код

# Імпортуємо модуль poplib для роботи з POP3-сервером
import poplib

# Вказуємо адресу POP3-сервера
# Тут стоїть приклад, у реальній роботі потрібно підставити свій сервер
pop3_server = "pop.example.com"

# Вказуємо порт POP3
# 110 — стандартний порт для звичайного POP3
port = 110

# Вказуємо логін для входу в поштову скриньку
username = "your_username"

# Вказуємо пароль для входу в поштову скриньку
password = "your_password"

# Створюємо підключення до POP3-сервера
mailbox = poplib.POP3(pop3_server, port)

# Передаємо логін на сервер
mailbox.user(username)

# Передаємо пароль на сервер
mailbox.pass_(password)

# Отримуємо список листів у поштовій скриньці
# Метод list() повертає інформацію про всі листи
response, messages, octets = mailbox.list()

# Перевіряємо, чи є хоча б один лист у скриньці
if messages:
    # Кількість листів дорівнює довжині списку messages
    last_message_number = len(messages)

    # Отримуємо вміст останнього листа
    # retr() повертає сирі рядки листа у вигляді bytes
    response, lines, octets = mailbox.retr(last_message_number)

    # Об'єднуємо всі рядки листа в один текст
    # Кожен рядок декодуємо з bytes у str
    message_content = "\n".join(line.decode("utf-8", errors="ignore") for line in lines)

    # Виводимо вміст останнього листа
    print(message_content)
else:
    # Якщо листів немає, виводимо повідомлення
    print("Поштова скринька порожня.")

# Коректно завершуємо сесію з POP3-сервером
mailbox.quit()