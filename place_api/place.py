import requests

class TestNewLocation():

    def __init__(self):
        pass

    def create_new_location(self):

        """Post"""
        base_url = 'https://rahulshettyacademy.com'
        post_res = '/maps/api/place/add/json'
        key = "?key=qaclick123"

        post_url = base_url + post_res + key
        # print(post_url)

        json_post = { 
            "location": { 
            "lat": -55.55555, 
            "lng": 55.55555 
            }, "accuracy": 55, 
            "name": "Test house", 
            "phone_number": "(999) 999 999 9999", 
            "address": "29, side layout, cohen 09", 
            "types": [
            "shoe park", 
            "shop"
            ],
            "website": "http://google.com", 
            "language": "French-IN"
        }

        result_post = requests.post(post_url, json = json_post)
        # print(result_post.text)
        # print(f"Status code: {result_post.status_code}")
        assert 200 == result_post.status_code

        check_post = result_post.json()
        check_info_post = check_post.get('status')
        # print(check_info_post)
        assert check_info_post == 'OK'
        # print('Статус ответа верный')

        place_id = check_post.get('place_id')
        # print(f"place_id: {place_id}")

        """Get"""
        get_res = '/maps/api/place/get/json'
        get_url = base_url + get_res + key + "&place_id=" + place_id
        # print(get_url)
        res_get = requests.get(get_url)
        print(res_get.text)
        print(f'status code {res_get.status_code}')
        assert 200 == res_get.status_code
        print('Статус ответа 200')



        put_res = '/maps/api/place/update/json'
        body = {
            "place_id":f"{place_id}",
            "address":"100 Lenina street, RU", 
            "key":"qaclick123" }
        
        put_url = base_url + put_res + key
        res_put = requests.put(put_url, json = body)
        print(res_put.text)
        assert 200 == res_put.status_code
        print("локация изменениа")
        res_get = requests.get(get_url)
        print(res_get.text)

        """Удаление"""

        del_res = "/maps/api/place/delete/json"
        del_url = base_url + del_res + key
        # print(del_url)

        del_body = {"place_id": place_id}

        res_del = requests.delete(del_url, json=del_body)
        print(res_del.text)
        assert 200 == res_del.status_code
        print('Локация удалена')




        

new_place = TestNewLocation()
new_place.create_new_location()


