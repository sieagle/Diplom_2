import pytest
import allure
import requests
from data import UserData
from endpoints import Endpoints

class TestLoginUser:
    @allure.title('Проверка авторизации пользователя')
    def test_login_existing_user(self):
        with allure.step('Отправить запрос на авторизацию существующего пользователя'):
            auth_user = UserData.all_filed
            login_user = requests.post(Endpoints.POST_LOGIN_USER, json= auth_user)
        with allure.step('Получить ответ об успешном входе'):
            assert login_user.status_code == 200 and login_user.json()["success"] is True

    @allure.title('Проверка авторизации пользователя с неверным логином и паролем')
    @pytest.mark.parametrize("payload", (UserData.invalid_login, UserData.invalid_password))
    def test_login_not_existing_users(self, payload):
        with allure.step('Отправка POST-запроса на авторизацию пользователя с неверным логином или паролем'):
            response = requests.post(Endpoints.POST_LOGIN_USER, data=payload)
        with allure.step('Проверить ошибку и код ошибки'):
            assert response.status_code == 401
        