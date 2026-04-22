import requests
import time

# Вказуємо API-ключ для сервісу 2Captcha та URL зображення CAPTCHA
#API_KEY = 'ВАШ_API_КЛЮЧ_2CAPTCHA'  # Замініть на ваш реальний API-ключ
#captcha_image = requests.get(CAPTCHA_URL).content

# Відправляємо зображення на розв'язання в сервіс 2Captcha
# Отримуємо ідентифікатор запиту для розв'язання CAPTCHA
# Починаємо цикл перевірки статусу розв'язання CAPTCHA
#while True:
    # Відправляємо запит на перевірку статусу розв'язання
    # Якщо CAPTCHA розв'язана, виводимо розв'язок
    # Якщо розв'язок ще не готовий, чекаємо 5 секунд і повторюємо запит
    # Якщо сталася помилка, виводимо повідомлення і припиняємо виконання


import requests
import base64
import time

# Вказуємо API-ключ для сервісу 2Captcha та URL зображення CAPTCHA
API_KEY = 'ВАШ_API_КЛЮЧ_2CAPTCHA'  # Замініть на ваш реальний API-ключ
CAPTCHA_URL = 'URL_ІЗОБРАЖЕННЯ_CAPTCHA'  # Замініть на реальний URL зображення CAPTCHA

# Завантажуємо зображення CAPTCHA
captcha_image = requests.get(CAPTCHA_URL).content

# Кодуємо зображення CAPTCHA в base64
captcha_base64 = base64.b64encode(captcha_image).decode('utf-8')

# Відправляємо зображення на розв'язання в сервіс 2Captcha
response = requests.post(
    'http://2captcha.com/in.php',
    data={
        'key': API_KEY,
        'method': 'base64',
        'body': captcha_base64,  # Передаємо закодоване зображення CAPTCHA в base64
        'json': 1  # Запитуємо відповідь у форматі JSON
    }
)

# Отримуємо ідентифікатор запиту для розв'язання CAPTCHA
request_id = response.json().get('request')

# Починаємо цикл перевірки статусу розв'язання CAPTCHA
while True:
    # Відправляємо запит на перевірку статусу розв'язання
    result = requests.get(f'http://2captcha.com/res.php?key={API_KEY}&action=get&id={request_id}&json=1').json()

    # Якщо CAPTCHA розв'язана, виводимо розв'язок
    if result.get('status') == 1:
        captcha_solution = result.get('request')
        print("Розв'язок CAPTCHA:", captcha_solution)
        break
    # Якщо розв'язок ще не готовий, чекаємо 5 секунд і повторюємо запит
    elif result.get('request') == 'CAPCHA_NOT_READY':
        time.sleep(5)
    # Якщо сталася помилка, виводимо повідомлення і припиняємо виконання
    else:
        raise Exception('Помилка при розв'язанні CAPTCHA: ' + result.get('request'))