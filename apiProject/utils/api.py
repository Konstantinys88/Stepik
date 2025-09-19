from utils.http_method import HttpMethod

base_url = 'https://rahulshettyacademy.com' 
api_key = '?key=qaclick123'

"""Метод для тестирования Google maps api"""
class GoogleMapsApi():

    """Метод для создания новой локации"""
    @staticmethod
    def create_new_place():
        post_resource = '/maps/api/place/add/json'
        json_body = { 
            "location": { 
            "lat": -38.383494, 
            "lng": 33.427362 
            }, "accuracy": 50, 
            "name": "Frontline house", 
            "phone_number": "(+91) 983 893 3937", 
            "address": "29, side layout, cohen 09", 
            "types": [
            "shoe park", 
            "shop"
            ],
            "website": "test","language": "French-IN"}

        post_url = base_url + post_resource + api_key
        print(post_url)
        result_post = HttpMethod.post(post_url,json_body)
        print(result_post.text)
        return result_post
    
    """Метод для проверки новой локации"""
    @staticmethod
    def get_new_place(place_id):
        get_resource = '/maps/api/place/get/json'
        get_url = base_url + get_resource + api_key + '&place_id=' + place_id
        print(get_url)
        result_get = HttpMethod.get(get_url)
        print(result_get.text)
        return result_get
    
    """Метод для проверки новой локации"""
    @staticmethod
    def put_new_place(place_id, addres):
        put_resource = '/maps/api/place/update/json'
        put_body = { 
            "place_id": place_id,
            "address": addres, 
            "key":"qaclick123" 
        }

        put_url = base_url + put_resource + api_key
        print(put_url)

        result_put = HttpMethod.put(put_url, put_body)
        print(result_put.text)
        return result_put
    
    @staticmethod
    def del_place(place_id):
        del_resurse = '/maps/api/place/delete/json'
        del_body = {
            "place_id": place_id
        }
                
        del_url = base_url + del_resurse + api_key
        print(del_resurse)

        result_del = HttpMethod.delete(del_url, del_body)
        print(result_del.text)
        return result_del