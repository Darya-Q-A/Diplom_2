import requests
from curl import URL
import allure

class DeleteUser:
    @staticmethod
    def delete_user(accessToken):
        """
        Удаляет пользователя.
        Требуется авторизация: accessToken в заголовке Authorization
        """
        headers = {"Authorization": accessToken}
        
        response = requests.delete(URL.DELETE_USER, headers=headers)
        return response