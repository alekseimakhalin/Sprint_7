import requests
BASE_URL = "https://qa-scooter.praktikum-services.ru"

class CourierAPI:
    @staticmethod
    def create_courier(login, password, first_name=None):
        payload = {"login": login, "password": password}
        if first_name:
            payload["firstName"] = first_name
        return requests.post(f'{BASE_URL}/api/v1/courier', data=payload)

    @staticmethod
    def login_courier(login, password):
        payload = {"login": login, "password": password}
        return requests.post(f'{BASE_URL}/api/v1/courier/login', data=payload)

    @staticmethod
    def delete_courier(courier_id):
        return requests.delete(f'{BASE_URL}/api/v1/courier/{courier_id}')
