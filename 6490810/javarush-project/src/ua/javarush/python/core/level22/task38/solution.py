import requests

# URL першого AJAX-запиту, скопійований з вкладки Network DevTools
url = 'https://openweathermap.org/themes/openweathermap/assets/js/smart_banner_android.js'

# Виконання HTTP-запиту
response = requests.get(url)

# Вивід статус-коду відповіді
print("Статус-код відповіді:", response.status_code)