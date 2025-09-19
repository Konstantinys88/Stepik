from requests import Response
from utils.api import GoogleMapsApi

"""Создание изменение и удаление новой локации"""
class TestCreatePlace():

    def test_create_new_place(self):

        print('Метод POST')
        result_post = GoogleMapsApi.create_new_place()
        check_post = result_post.json()
        place_id = check_post.get('place_id')


        print('Метод GET')
        result_get = GoogleMapsApi.get_new_place(place_id)

        print('Метод PUT')
        result_put = GoogleMapsApi.put_new_place(place_id, "Moscow")

        print('Метод GET')
        result_get = GoogleMapsApi.get_new_place(place_id)

        print("Метод DELETE")
        result_del = GoogleMapsApi.del_place(place_id)
