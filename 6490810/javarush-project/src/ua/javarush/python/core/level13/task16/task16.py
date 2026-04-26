# Відправка пошти за допомогою SMTP

# Напишіть програму, яка підключається до SMTP-сервера, аутентифікується і відправляє листа.

# Імпортуємо модуль smtplib для роботи з SMTP-сервером
import smtplib

# Імпортуємо MIMEText, щоб зручно створити текст листа
from email.mime.text import MIMEText

# Напишіть тут ваш код

try:
    # Адреса SMTP-сервера
    smtp_server = "smtp.gmail.com"

    # Порт для захищеного з'єднання TLS
    smtp_port = 587

    # Логін від поштового акаунта відправника
    username = "your_email@gmail.com"

    # Пароль або пароль додатка від поштового акаунта
    password = "your_password"

    # Адреса відправника
    sender_email = "your_email@gmail.com"

    # Адреса отримувача
    receiver_email = "receiver@example.com"

    # Тема листа
    subject = "Тестовий лист"

    # Текст листа
    body = "Привіт! Це тестовий лист, відправлений через SMTP."

    # Створюємо об'єкт листа з текстом
    message = MIMEText(body, "plain", "utf-8")

    # Вказуємо тему листа
    message["Subject"] = subject

    # Вказуємо адресу відправника
    message["From"] = sender_email

    # Вказуємо адресу отримувача
    message["To"] = receiver_email

    # Створюємо з'єднання з SMTP-сервером
    server = smtplib.SMTP(smtp_server, smtp_port)

    # Переводимо з'єднання в режим TLS-шифрування
    server.starttls()

    # Виконуємо аутентифікацію на SMTP-сервері
    server.login(username, password)

    # Відправляємо листа
    # sender_email — хто відправляє
    # receiver_email — кому відправляємо
    # message.as_string() — готовий лист у текстовому форматі
    server.sendmail(sender_email, receiver_email, message.as_string())

    # Закриваємо з'єднання із сервером після відправки
    server.quit()

    # Виводимо повідомлення про успішну відправку
    print("Лист успішно відправлено.")

except smtplib.SMTPAuthenticationError:
    # Ця помилка виникає, якщо неправильний логін або пароль
    print("Помилка аутентифікації: перевірте логін або пароль.")

except smtplib.SMTPException as error:
    # Тут обробляються інші SMTP-помилки
    print("Сталася SMTP-помилка:", error)

except Exception as error:
    # Загальна обробка інших можливих помилок
    print("Сталася помилка:", error)