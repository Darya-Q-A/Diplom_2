import requests
from curl import URL
import allure

class AddUser:
    @staticmethod
    @allure.step("Создание заказа")
    def data_ingredient():
        return requests.get(URL.DATA_INGREDIENT)