import pytest
from helper import GenerateRandom
from api_methods.add_user_method import AddUser
from api_methods.login_user_method import LoginUser
from api_methods.add_order_method import AddOrder
from api_methods.delete_user_method import DeleteUser
from curl import URL
import allure


DUPLICATE_LOGIN_MSG = "User already exists"
MISSING_DATA_MSG = "Email, password and name are required fields"

class TestAddUser:

    @allure.step("Тест на создание/регистрацию пользователя")
    @allure.description("Тест проверяет возможность создания пользователя")
    def test_add_user(self):
        user_data = GenerateRandom.generate_user_body()
        response = AddUser.register_new_user(user_data=user_data)
        response_join = response.json()

        assert response.status_code == 200, f"Ожидался код 200, но получен {response.status_code}"
        assert response.json()["success"] == True
        assert "accessToken" in response.json()

        #чистим за собой базу
        access_token = response_join["accessToken"]
        delete_response = DeleteUser.delete_user(access_token)
        assert delete_response.status_code == 202, f"Удалить не удалось, статус {delete_response.status_code}"


    @allure.step("Тест на невозможность создать двух одинаковых пользователей")
    @allure.description("Тест проверяет код и текст ошибки при попытке создать дубля пользователя")
    def test_cannot_add_user(self, user_for_create):
        duplicate_data = {
        "email": user_for_create["email"],
        "password": user_for_create["password"],
        "name": user_for_create["name"]
        }

        # повторная попытка создать уже существующего пользователя 
        second_response = AddUser.register_new_user(user_data = duplicate_data)

        assert second_response.status_code == 403, f"Ожидался код 403, но получен {second_response.status_code}"
        assert second_response.json()["message"] == DUPLICATE_LOGIN_MSG, f"Ожидался ответ {DUPLICATE_LOGIN_MSG}, но получен {second_response.json()}"

    @allure.step("Негативный тест: возврат ошибки при отсутствии одного из полей при создании пользователя")
    @allure.description("Тест проверяет код и текст ошибки при отсутствии обязательного поля")
    @pytest.mark.parametrize("remote_field", ["email", "password", "name"])
    def test_create_courier_missing_field(self, remote_field):
        user_data = GenerateRandom.generate_user_body()
        user_data.pop(remote_field)  # Удаляем обязательное поле    
        response = AddUser.register_new_user(user_data=user_data)

        assert response.status_code == 403, f"Ожидался код 403, но получен {response.status_code}"
        assert response.json()["message"] == MISSING_DATA_MSG, f"Ожидался ответ {MISSING_DATA_MSG}, но получен {response.json()}"
 