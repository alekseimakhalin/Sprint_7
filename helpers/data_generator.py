import requests
import random
import string

BASE_URL = "https://qa-scooter.praktikum-services.ru"

def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def register_new_courier_and_return_login_password():
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }
    response = requests.post(f'{BASE_URL}/api/v1/courier', data=payload)
    if response.status_code == 201:
        return [login, password, first_name]
    return []
