import requests
from requests.exceptions import RequestException

# Список фіктивних проксі-серверів
proxies = [
    {"http": "http://123.45.67.89:8080", "https": "https://123.45.67.89:8080"},
    {"http": "http://98.76.54.32:8000", "https": "https://98.76.54.32:8000"},
    {"http": "http://11.22.33.44:3128", "https": "https://11.22.33.44:3128"}
]

# URL для запиту
url = 'https://httpbin.org/ip'

# Функція для відправки запиту
def get_ip_via_proxy(proxy):
    try:
        response = requests.get(url, proxies=proxy, timeout=5)
        response.raise_for_status()
        return response.json()["origin"]
    except RequestException:
        return "Помилка підключення"

# Відправка запитів і виведення результату
for i, proxy in enumerate(proxies, start=1):
    ip = get_ip_via_proxy(proxy)
    print(f"Запит {i}, IP-адреса, видима сервером: {ip}")