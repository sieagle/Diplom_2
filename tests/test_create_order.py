import allure
import requests
from endpoints import Endpoints
from data import UserData , Ingridients, Burger

class TestCreateOrder:
    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_auth_user(self):
        with allure.step('Авторизовать пользователя'):
            auth_user = UserData.all_filed
            login_user = requests.post(Endpoints.POST_LOGIN_USER, json= auth_user)
            token = login_user.json()["accessToken"]
        with allure.step("Отправка POST-запроса на создание заказа авторизованным пользователем"):
            response = requests.post(
            Endpoints.POST_CREATE_ORDER,
            headers={'Authorization': token},
            data= Burger.burger
            )
        with allure.step('Проверка ответа об успешном создании заказа'):
            assert response.status_code == 200 and response.json()["success"] is True

    @allure.title('Проверка создания заказа неавторизованным пользователем')
    def test_create_order_not_auth_user(self):
        with allure.step('Отправка POST-запроса на создание заказа неавторизованным пользователем'):
            response = requests.post(
            Endpoints.POST_CREATE_ORDER,
            data= Burger.burger
            )
        with allure.step('Проверка ответа'):
            assert response.status_code == 200 and response.json()["success"] is True

    @allure.title('Проверка создания заказа с ингридиентами')
    def test_create_order_with_ing(self):
        with allure.step('Авторизовать пользователя и выбрать ингридиенты'):
            auth_user = UserData.all_filed
            login_user = requests.post(Endpoints.POST_LOGIN_USER, json= auth_user)
            token = login_user.json()["accessToken"]
            headers = {"Authorization": token}
            payload = {"ingredients": [Ingridients.flurescent_bun, Ingridients.beef_meteor, Ingridients.cheese, Ingridients.galactic_sause, Ingridients.mini_salat] }
        
        with allure.step('Отправить запрос на создание заказа бургера с ингредиентами'):
            response = requests.post(Endpoints.POST_CREATE_ORDER, json=payload, headers=headers)
        
        with allure.step('Проверить ответ об успешном создании заказа'):
            assert response.status_code == 200 and response.json()["success"] is True

    @allure.title('Проверка создания заказа без ингридиентов')
    def test_create_order_without_ing(self):
        with allure.step('Авторизовать пользователя и выбрать пустой массив'):
            auth_user = UserData.all_filed
            login_user = requests.post(Endpoints.POST_LOGIN_USER, json= auth_user)
            token = login_user.json()["accessToken"]
            headers = {"Authorization": token}
            payload = {"ingredients": []}
        with allure.step('Отправить запрос на создание заказа бургера без ингредиентов'):
            response = requests.post(Endpoints.POST_CREATE_ORDER, json=payload, headers=headers)

        with allure.step('Проверить ответ об ошибке создания заказа'):
            assert response.status_code == 400 and response.json()["success"] is False

    def test_create_order_with_invalid_cache_ing_faild(self):
        with allure.step('Авторизовать пользователя и выбрать ингридиенты с неверным кешем'):
            auth_user = UserData.all_filed
            login_user = requests.post(Endpoints.POST_LOGIN_USER, json= auth_user)
            token = login_user.json()["accessToken"]
            headers = {"Authorization": token}
            payload = {"ingredients": Ingridients.wrong_cache_ing }
        
        with allure.step('Отправить запрос на создание заказа бургера с ингредиентами с неверным кешем'):
            response = requests.post(Endpoints.POST_CREATE_ORDER, json=payload, headers=headers)
        
        with allure.step('Проверить ответ об успешном создании заказа'):
            assert response.status_code == 500
