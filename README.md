# Sprint_7 - API Tests for Yandex Samokat

## Описание
Автотесты для API учебного сервиса Яндекс Самокат

## Структура проекта
- `api/` - методы для работы с API
- `helpers/` - вспомогательные функции
- `tests/` - тесты

## Установка
```bash
pip install -r requirements.txt
```

## Запуск тестов
```bash
pytest tests/ -v
```

## Allure отчёт
```bash
pytest tests/ --alluredir=allure_results
allure serve allure_results
```

## Тест-кейсы
- Создание курьера - 7 тестов
- Логин курьера - 6 тестов
- Создание заказа - 5 тестов (с параметризацией)
- Список заказов - 2 теста
