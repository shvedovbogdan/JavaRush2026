import requests

# Приклад: передбачається, що ви вже отримали cookies з вкладки Application в DevTools
cookies = {
    'session_id': 'your_session_id',
    'auth_token': 'your_auth_token'
}

# URL захищеної сторінки
url = 'https://example.com/protected-page'

# Відправка GET-запиту з cookies
response = requests.get(url, cookies=cookies)

# Перевірка успішності запиту
if response.status_code == 200:
    # Виведення даних на екран
    print("Дані з захищеної сторінки:")
    print(response.text)
else:
    print("Не вдалося отримати доступ до захищеної сторінки. Код помилки:", response.status_code)