import pytest
import requests
import faker
from helper import GenerateRandom
from api_methods.add_user_method import AddUser
from api_methods.login_user_method import LoginUser
from api_methods.add_order_method import AddOrder
from api_methods.delete_user_method import DeleteUser
from helper import GenerateRandom
from curl import URL


'''фикстура регистрации и авторизации пользователя'''
@pytest.fixture
def user_for_create():
    
    user_data = GenerateRandom.generate_user_body()
    response = AddUser.register_new_user(user_data=user_data)
    auth_response = LoginUser.login_user({
        "email": user_data["email"],
        "password": user_data["password"]
    })
    
    response_json = response.json()

    yield {
        "email": user_data["email"],
        "password": user_data["password"],
        "name": user_data["name"],
        "accessToken": response_json["accessToken"],
        "refreshToken": response_json["refreshToken"]
    }

    # Удаляем пользователя после теста
    DeleteUser.delete_user(response_json["accessToken"])


