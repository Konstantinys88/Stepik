from requests import Response
import allure

from utils.checking import Checking
from utils.api import GoogleMapsApi
import json


"""Создание изменение и удаление новой локации"""
@allure.epic("Yesy create place")
class TestCreatePlace():

    @allure.description('Test create, update, delete new place')
    def test_create_new_place(self):

        print('Метод POST')
        result_post = GoogleMapsApi.create_new_place()
        check_post = result_post.json()
        place_id = check_post.get('place_id')
        Checking.check_status_code(result_post, 200)
        token = json.loads(result_post.text)
        # print(list(token))
        Checking.check_json_token(result_post, ['status', 'place_id', 'scope', 'reference', 'id'])
        Checking.check_json_value(result_post, 'status', 'OK')


        print('Метод GET')
        result_get = GoogleMapsApi.get_new_place(place_id)
        Checking.check_status_code(result_get, 200)
        token = json.loads(result_get.text)
        # print(list(token))
        Checking.check_json_token(result_get, ['location', 'accuracy', 'name', 'phone_number', 'address', 'types', 'website', 'language'])
        Checking.check_json_value(result_get, 'phone_number', '(+91) 983 893 3937')

        print('Метод PUT')
        result_put = GoogleMapsApi.put_new_place(place_id, "Moscow")
        Checking.check_status_code(result_put, 200)
        Checking.check_json_token(result_put, ['msg'])
        # Checking.check_json_value(result_put, "address", "Moscow")
       

        print('Метод GET PUT')
        result_get = GoogleMapsApi.get_new_place(place_id)
        Checking.check_status_code(result_get, 200)

        print("Метод DELETE")
        result_del = GoogleMapsApi.del_place(place_id)
        Checking.check_status_code(result_del, 200)
        token = json.loads(result_del.text)
        # print(list(token))
        Checking.check_json_token(result_del, ['status'])
        Checking.check_json_value(result_del, 'status', 'OK')

        print('Метод GET DEL')
        result_get = GoogleMapsApi.get_new_place(place_id)
        Checking.check_status_code(result_get, 404)
        Checking.check_json_search_vord_invalid_value(result_get, 'msg', 'Get operation failed, looks like place_id')


        print("Тестирование прошло успешно")