import string
import random
import allure

class RandomString:
    @allure.title('Генерация рандомной строки')
    @allure.description('Сгенерировать рандомную строку для дальнейшего создания пользователя')
    def generate_random_string(length = 10):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

