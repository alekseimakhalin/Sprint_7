import pytest
import allure
from api.courier_api import CourierAPI
from helpers.data_generator import generate_random_string

@allure.feature('Создание курьера')
class TestCourierCreation:
    @allure.title('Курьера можно создать')
    def test_create_courier_success(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        response = CourierAPI.create_courier(login, password, first_name)
        assert response.status_code == 201
        assert response.json() == {"ok": True}
    
    @allure.title('Нельзя создать двух одинаковых курьеров')
    def test_create_duplicate_courier(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        response1 = CourierAPI.create_courier(login, password, first_name)
        assert response1.status_code == 201
        response2 = CourierAPI.create_courier(login, password, first_name)
        assert response2.status_code == 409
        assert response2.json()["message"] == "Этот логин уже используется. Попробуйте другой."
    
    @allure.title('Для создания курьера нужно передать все обязательные поля')
    @pytest.mark.parametrize('missing_field, payload', [
        ('login', {'password': '1234', 'firstName': 'Test'}),
        ('password', {'login': 'test_user', 'firstName': 'Test'}),
    ])
    def test_create_courier_missing_fields(self, missing_field, payload):
        login = payload.get('login', '')
        password = payload.get('password', '')
        first_name = payload.get('firstName', None)
        response = CourierAPI.create_courier(login, password, first_name)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]
    
    @allure.title('Запрос возвращает правильный код ответа')
    def test_create_courier_status_code(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        response = CourierAPI.create_courier(login, password)
        assert response.status_code == 201
    
    @allure.title('Успешный запрос возвращает ok true')
    def test_create_courier_response_body(self):
        login = generate_random_string(10)
        password = generate_random_string(10)
        response = CourierAPI.create_courier(login, password)
        assert response.json() == {"ok": True}
    
    @allure.title('Если одного из полей нет, запрос возвращает ошибку')
    def test_create_courier_missing_login(self):
        password = generate_random_string(10)
        response = CourierAPI.create_courier('', password)
        assert response.status_code == 400
        assert "Недостаточно данных" in response.json()["message"]
    
    @allure.title('Если создать пользователя с логином, который уже есть, возвращается ошибка')
    def test_create_courier_existing_login(self):
        login = generate_random_string(10)
        password1 = generate_random_string(10)
        password2 = generate_random_string(10)
        response1 = CourierAPI.create_courier(login, password1)
        assert response1.status_code == 201
        response2 = CourierAPI.create_courier(login, password2)
        assert response2.status_code == 409
        assert response2.json()["message"] == "Этот логин уже используется. Попробуйте другой."
