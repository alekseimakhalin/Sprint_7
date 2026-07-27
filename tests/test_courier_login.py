import pytest
import allure
from api.courier_api import CourierAPI
from helpers.data_generator import generate_random_string

@allure.feature('Логин курьера')
class TestCourierLogin:
    @allure.title('Курьер может авторизоваться')
    def test_login_courier_success(self, create_and_delete_courier):
        courier = create_and_delete_courier
        assert courier is not None
        response = CourierAPI.login_courier(courier['login'], courier['password'])
        assert response.status_code == 200
        assert "id" in response.json()
        assert response.json()["id"] > 0

    @allure.title('Для авторизации нужно передать все обязательные поля')
    def test_login_required_fields(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        response1 = CourierAPI.login_courier(login, '')
        assert response1.status_code == 400
        assert "Недостаточно данных" in response1.json()["message"]
        response2 = CourierAPI.login_courier('', password)
        assert response2.status_code == 400
        assert "Недостаточно данных" in response2.json()["message"]

    @allure.title('Система вернёт ошибку, если неправильно указать логин или пароль')
    def test_login_wrong_credentials(self, create_and_delete_courier):
        courier = create_and_delete_courier
        assert courier is not None
        response1 = CourierAPI.login_courier('wrong_login', courier['password'])
        assert response1.status_code == 404
        assert response1.json()["message"] == "Учетная запись не найдена"
        response2 = CourierAPI.login_courier(courier['login'], 'wrong_password')
        assert response2.status_code == 404
        assert response2.json()["message"] == "Учетная запись не найдена"

    @allure.title('Если какого-то поля нет, запрос возвращает ошибку')
    def test_login_missing_fields(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        CourierAPI.create_courier(login, password)
        response = CourierAPI.login_courier('', password)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]

    @allure.title('Если авторизоваться под несуществующим пользователем, запрос возвращает ошибку')
    def test_login_nonexistent_user(self):
        fake_login = generate_random_string(10)
        fake_password = generate_random_string(10)
        response = CourierAPI.login_courier(fake_login, fake_password)
        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    @allure.title('Успешный запрос возвращает id')
    def test_login_returns_id(self, create_and_delete_courier):
        courier = create_and_delete_courier
        assert courier is not None
        response = CourierAPI.login_courier(courier['login'], courier['password'])
        assert response.status_code == 200
        assert "id" in response.json()
        assert isinstance(response.json()["id"], int)
