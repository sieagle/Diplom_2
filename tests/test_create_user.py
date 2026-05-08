import pytest
import requests
import allure
from endpoints import Endpoints
from data import UserData



class TestCreateUser:
    @allure.title('Проверка создания уникального пользователя')
    def test_create_unique_user(self, create_random_user):
        with allure.step('Сгенерировать данные для создания нового пользователя'):
            payload = create_random_user
        with allure.step('Отправка POST-запроса на регистрацию нового пользователя'):
            response = requests.post(Endpoints.POST_CREATE_USER, data=payload)
        with allure.step('Проверка успешного создания нового пользователя'):
            assert response.status_code == 200 and response.json()["success"] is True
        token = response.json()["accessToken"]
        with allure.step("Удаление созданного пользователя после теста"):
            requests.delete(Endpoints.DELETE_USER, headers={'Authorization': token})

    @allure.title('Проверка создания пользователя, который уже существует')
    def test_create_user_which_created_alreday_failed(self, create_and_delete_user):
        with allure.step('Создать юзера'):
            payload = create_and_delete_user[1]
        with allure.step('Попытаться создать юзера с такими же данными'):
            response = requests.post(Endpoints.POST_CREATE_USER, data=payload)
        with allure.step('Проверка ответа об ошибке'):
            assert response.json()["success"] is False and response.json()["message"] == "User already exists"
    
    @allure.title('Проверка создания пользователя без заполнения одного из обязательных полей')
    @pytest.mark.parametrize("payload", (UserData.no_email, UserData.no_password, UserData.no_name))
    def test_create_user_without_filling_one_required_fields_failed(self, payload):
        with allure.step('Отправка POST-запроса на регистрацию нового пользователя без одного из обязательных полей'):
            response = requests.post(Endpoints.POST_CREATE_USER, data=payload)
        with allure.step('Проверка кода ошибки 403'):
            assert response.status_code == 403


