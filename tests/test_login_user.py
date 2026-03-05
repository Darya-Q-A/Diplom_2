import pytest
from helper import GenerateRandom
from api_methods.add_user_method import AddUser
from api_methods.login_user_method import LoginUser
from api_methods.add_order_method import AddOrder
from api_methods.delete_user_method import DeleteUser
from curl import URL
import allure

class TestLoginUser:
    
    @allure.step("Тест на успешную авторизацию пользователя")
    @allure.description("Тест проверяет код и ответ")
    
    def test_login_user(self, user_for_create):
  
        login_data = {
            "email": user_for_create["email"],
            "password": user_for_create["password"]
        }

        response = LoginUser.login_user(login_data)
        
        assert response.status_code == 200, f"Ожидался код 200, но получен {response.status_code}"
        assert response.json()["success"] == True
        assert "accessToken" in response.json()

    @allure.step("Тест на получение ошибки при попытке авторизации с неверным email/password")
    @allure.description("Тест проверяет код и ответ")
    @pytest.mark.parametrize("invalid_field", ["email", "password"])
    def test_login_user_with_invalid_field(self, invalid_field, user_for_create):
        login_data = {
            "email": user_for_create["email"],
            "password": user_for_create["password"]
        }
        
        login_data[invalid_field] = 'change'
        response = LoginUser.login_user(login_data)

        assert response.status_code == 401, f"Ожидался код 401, но получен {response.status_code}"
        assert response.json()["success"] == False
        