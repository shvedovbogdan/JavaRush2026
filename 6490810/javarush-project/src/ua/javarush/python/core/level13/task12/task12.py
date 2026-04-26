# Використання проксі-сервера з модулем http.client

# Напишіть програму, яка відправляє GET-запит через проксі-сервер з використанням бібліотеки http.client.

# Напишіть тут ваш код

# Імпортуємо модуль http.client для виконання HTTP-запитів
import http.client


# Вказуємо адресу проксі-сервера
proxy_host = "proxy.example.com"
# Вказуємо порт проксі-сервера
proxy_port = 8080

# proxy_host = "127.0.0.1"
# proxy_port = 8080


# Вказуємо цільовий сайт, до якого хочемо звернутися через проксі
target_host = "example.com"

# Створюємо HTTP-з'єднання саме з проксі-сервером
conn = http.client.HTTPConnection(proxy_host, proxy_port)

# Формуємо GET-запит через проксі
# У path передаємо повний URL цільового ресурсу
conn.request("GET", f"http://{target_host}/", headers={"Host": target_host})

# Отримуємо відповідь від сервера
response = conn.getresponse()

# Виводимо HTTP-статус відповіді
print(response.status)

# Виводимо тіло відповіді, декодуючи байти у текст
print(response.read().decode())

# Закриваємо з'єднання після завершення роботи
conn.close()