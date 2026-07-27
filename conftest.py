import pytest
from helpers.data_generator import register_new_courier_and_return_login_password
from api.courier_api import CourierAPI

@pytest.fixture
def create_and_delete_courier():
    courier_data = register_new_courier_and_return_login_password()
    if courier_data:
        login, password, first_name = courier_data
        yield {"login": login, "password": password, "first_name": first_name}
        response = CourierAPI.login_courier(login, password)
        if response.status_code == 200:
            courier_id = response.json().get("id")
            if courier_id:
                CourierAPI.delete_courier(courier_id)
    else:
        yield None

@pytest.fixture
def order_data():
    return {
        "first_name": "Naruto",
        "last_name": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metro_station": "4",
        "phone": "+7 800 355 35 35",
        "rent_time": 5,
        "delivery_date": "2026-07-30",
        "comment": "Saske, come back to Konoha"
    }
