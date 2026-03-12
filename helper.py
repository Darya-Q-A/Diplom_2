import requests
import random
import string
from curl import URL
from faker import Faker
import uuid


class GenerateRandom:
    #Генерация данных для создания пользователя
    @staticmethod
    def generate_user_body():
        
        faker = Faker()
        unique_id = str(uuid.uuid4())[:8]  # добавляем уникальный идентификатор
        return {
            "email": f"{faker.user_name()}_{unique_id}@test.com",  # теперь точно будет уникальный
            "password": faker.password(),
            "name": faker.first_name()
        }

# Регистрирует нового пользователя и возвращает список [email, password]
    # Если регистрация не удалась, возвращает пустой список
    @staticmethod
    def register_new_user_and_return_login_password():
        # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
        def generate_random_string(length):
            letters = string.ascii_lowercase
            random_string = ''.join(random.choice(letters) for i in range(length))
            return random_string

        login_pass = []
        
        # генерируем логин, пароль и имя пользователя
        email = generate_random_string(20)
        password = generate_random_string(10)
        name = generate_random_string(10)

        # собираем тело запроса
        payload = {
            "email": email,
            "password": password,
            "name": name
        }

        # отправляем запрос на регистрацию пользователя
        response = requests.post(URL.ADD_USER, json=payload)

        # если регистрация прошла успешно (код ответа 200), добавляем в список email и пароль пользователя (для дальнейшей авторизации)
        if response.status_code == 200:
            login_pass.append(email)
            login_pass.append(password)

        return login_pass
    
    #Генерирует случайную строку, похожую на хеш"
    @staticmethod
    def generate_invalid_hash(length=24):
        
        chars = string.ascii_lowercase + string.digits
        return ''.join(random.choice(chars) for _ in range(length))