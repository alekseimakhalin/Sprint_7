import pytest
import allure
from api.orders_api import OrdersAPI

@allure.feature('Создание заказа')
class TestCreateOrder:
    @allure.title('Можно указать один из цветов — BLACK или GREY')
    @pytest.mark.parametrize('color', [["BLACK"], ["GREY"]])
    def test_create_order_single_color(self, order_data, color):
        order_data["color"] = color
        response = OrdersAPI.create_order(**order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert response.json()["track"] > 0

    @allure.title('Можно указать оба цвета')
    def test_create_order_both_colors(self, order_data):
        order_data["color"] = ["BLACK", "GREY"]
        response = OrdersAPI.create_order(**order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert response.json()["track"] > 0

    @allure.title('Можно совсем не указывать цвет')
    def test_create_order_no_color(self, order_data):
        response = OrdersAPI.create_order(**order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert response.json()["track"] > 0

    @allure.title('Тело ответа содержит track')
    def test_create_order_response_contains_track(self, order_data):
        response = OrdersAPI.create_order(**order_data)
        assert response.status_code == 201
        assert "track" in response.json()
        assert response.json()["track"] is not None

    @allure.title('Создание заказа с разными комбинациями цветов (параметризация)')
    @pytest.mark.parametrize('color, expected_status', [
        (["BLACK"], 201),
        (["GREY"], 201),
        (["BLACK", "GREY"], 201),
        (None, 201)
    ])
    def test_create_order_parametrized(self, order_data, color, expected_status):
        if color is not None:
            order_data["color"] = color
        response = OrdersAPI.create_order(**order_data)
        assert response.status_code == expected_status
        if response.status_code == 201:
            assert "track" in response.json()
