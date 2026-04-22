import requests

# Встановлюємо URL
url = "https://httpbin.org/user-agent"

# Визначаємо підроблений User-Agent для Safari на macOS
headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/14.0 Safari/605.1.15"
}

# Відправляємо HTTP-запит з підробленим User-Agent


# Виводимо вміст відповіді сервера