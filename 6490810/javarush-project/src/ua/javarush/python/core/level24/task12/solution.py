import requests
import random
import time
from fake_useragent import UserAgent
from bs4 import BeautifulSoup

# Вкажіть свій API-ключ 2Captcha
CAPTCHA_API_KEY = 'YOUR_2CAPTCHA_API_KEY'
# URL цільового сайту
TARGET_URL = 'https://example.com'

# Функція для отримання випадкового User-Agent
def get_random_user_agent():
    return UserAgent().random

# Функція для додавання випадкової затримки
def random_delay():
    delay = random.uniform(2, 5)
    time.sleep(delay)
    print(f"Затримка {delay:.2f} секунд.")

# Функція для запиту рішення CAPTCHA
def request_captcha_solution(captcha_site_key, url):
    response = requests.post('http://2captcha.com/in.php', data={
        'key': CAPTCHA_API_KEY,
        'method': 'userrecaptcha',
        'googlekey': captcha_site_key,
        'pageurl': url,
        'json': 1
    }).json()
    return response['request']

# Функція для перевірки стану рішення CAPTCHA
def get_captcha_result(captcha_id):
    while True:
        time.sleep(5)
        response = requests.get('http://2captcha.com/res.php', params={
            'key': CAPTCHA_API_KEY,
            'action': 'get',
            'id': captcha_id,
            'json': 1
        }).json()
        if response['status'] == 1:
            return response['request']
        elif response['request'] != 'CAPCHA_NOT_READY':
            raise Exception(f'Помилка рішення CAPTCHA: {response["request"]}')

# Функція для вилучення site-key з HTML
def get_captcha_site_key(html_content):
    soup = BeautifulSoup(html_content, 'html.parser')
    site_key_element = soup.find('div', {'data-sitekey': True})
    if site_key_element:
        return site_key_element['data-sitekey']
    else:
        raise Exception('Site-key не знайдений на сторінці.')

# Основна функція для запиту сторінки і рішення CAPTCHA
def fetch_page_content():
    session = requests.Session()

    # Перший запит для отримання сторінки і site-key
    random_delay()
    headers = {'User-Agent': get_random_user_agent()}
    response = session.get(TARGET_URL, headers=headers)

    # Перевірка і рішення CAPTCHA за необхідності
    if 'site-key' in response.text:
        captcha_site_key = get_captcha_site_key(response.text)
        print("Розв'язуємо CAPTCHA...")

        # Запит рішення CAPTCHA


        # Повторний запит з вирішеною CAPTCHA


    return response.text

# Запуск програми
def main():
    try:
        page_content = fetch_page_content()
        print(page_content)
    except Exception as e:
        print("Сталася помилка:", e)

main()