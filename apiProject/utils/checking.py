from requests import Response
import json

"""Методы для проверки запросов"""
class Checking():

    """Метод для проверки статус кода"""
    @staticmethod
    def check_status_code(response: Response, status_code):
        assert status_code == response.status_code
        if response.status_code == status_code:
            print(f'Успешно: Status code {response.status_code}')
        else:
            print(f'Ошибка')    

    """Метод для проверки наличия полей в ответе запроса"""   
    @staticmethod
    def check_json_token(response: Response, expected_value):
        token = json.loads(response.text)
        assert list(token) == expected_value
        print("Все поля присутствуют")

    """Метод для проверки значений обязательных полей в ответе запроса"""
    @staticmethod    
    def check_json_value(response: Response, field_name ,expected_value):
        check = response.json()
        check_info = check.get(field_name)
        assert check_info == expected_value
        print(f"{field_name}: верен!")


    """Метод для проверки значений обязательных полей в ответе запроса по заданному слову"""
    @staticmethod    
    def check_json_search_vord_invalid_value(response: Response, field_name ,search_world):
        check = response.json()
        check_info = check.get(field_name)
        if search_world in check_info:
            print(f"{field_name}: верен!")    
        else:
            print("Ошибка")