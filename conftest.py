import pytest
import requests
import allure
from helpers import RandomString
from data import UserData
from endpoints import Endpoints



@allure.title('Создание рандомного пользователя')
@pytest.fixture()
def create_random_user():
    user_email = f'{RandomString.generate_random_string()}@mail.ru'
    user_password = RandomString.generate_random_string()
    user_name = RandomString.generate_random_string()

    user = {
        "email": user_email,
        "password": user_password,
        "name": user_name
            }
    return user

@allure.title('Создание и удаление пользователя')
@pytest.fixture()
def create_and_delete_user(create_random_user):
    payload = create_random_user
    response = requests.post(Endpoints.POST_CREATE_USER, data=payload)
    token = response.json()["accessToken"]
    yield response, payload, token
    requests.delete(Endpoints.POST_CREATE_USER, headers={'Authorization': token})