import requests

class NewLocation():

    def __init__(self):
        pass

    def create_new_location(self):
        """Создаем новую локацию метод POST"""
        print('СОЗДАЕМ НОВЫЕ ЛОКАЦИИ')
        try: 
            base_url = 'https://rahulshettyacademy.com'
            post_res = '/maps/api/place/add/json'
            key = "?key=qaclick123"

            post_url = base_url + post_res + key

            """Создаем файл для записи"""
            file = open('doc/place_id.txt', 'w')

            """В цикле создаем 5 локаций"""
            for i in range(5):
                json_post = { 
                    "location": { 
                    "lat": -55.55555, 
                    "lng": 55.55555 
                    }, "accuracy": 55, 
                    "name": f"Test house: {i}", 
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
                print(result_post.text)
                check_post = result_post.json()
                assert 200 == result_post.status_code
                if result_post.status_code != 200 or check_post.get('status') != 'OK':
                    print(f"Ошибка при создании локации №{i}: {result_post.text}.")
                else:
                    print(f"Локация №{i + 1} создана.")    
                            
                place_id = check_post.get('place_id')

                """Записываем place_id в файл"""
                file.write(f'{place_id}\n')
            
            file.close()
        except:
            print("При создании локации произошла ошибка")

        """Метод GET"""
        try:    
            print('ПОЛУЧАЕМ ЛОКАЦИИ')
            get_res = '/maps/api/place/get/json'

            """Читаем place_id из файла и записываем в список"""
            place_id_file = open('doc/place_id.txt', 'r')
            lines_place_id = place_id_file.read().splitlines()      
            # print(lines_place_id)   
            place_id_file.close()                     

            """Перебираем список с place_id и вы водим сообщение о статусе обьекта"""
            for i in range(len(lines_place_id)):    
                get_url = base_url + get_res + key + f"&place_id={lines_place_id[i]}"
                # print(get_url)
                res_get = requests.get(get_url)    
                print(f'Status code = {res_get.status_code}')
                assert 200 == res_get.status_code
                if res_get.status_code != 200:
                    print(f'Обьект с place_id: {lines_place_id[i]} не существует')   
                else:
                    print(f'Обьект с place_id: {lines_place_id[i]} существует: {res_get.text}')      
        except:
            print('При получении данных произошла ошибка')

        """Метод DELETE"""    
        try:
            print('УДАЛЯЕМ НЕ НУЖНЫЕ НОВЫЕ ЛОКАЦИИ')
            del_res = "/maps/api/place/delete/json"
            del_url = base_url + del_res + key
            # print(del_url)
            
            for i in range(len(lines_place_id)):   
                if i == 1 or i == 3:
                    del_body = {"place_id": lines_place_id[i]}
                    res_del = requests.delete(del_url, json=del_body)
                    print(res_del.text)
                    assert 200 == res_del.status_code
                    print(f'Локация c place_id: {lines_place_id[i]} удалена')
        except:
            print('При удалении возникла ошибка')    


        """GET Узнаем какие локации сушествуют"""
        try:    
            print('УЗНАЕМ КАКИЕ ЛОКАЦИИ СУЩЕСТВУЮТ')
            get_res = '/maps/api/place/get/json'

            """Читаем place_id из файла и записываем в список"""
            place_id_file = open('doc/place_id.txt', 'r')
            lines_place_id = place_id_file.read().splitlines()      
            place_id_file.close()                     

            """Перебираем список с place_id и вы водим сообщение о статусе обьекта, записываем в списки существующиие и не сущестьвующие локации"""
            locations_exist = []    
            locations_not_exist = []  
            """Создаем новый файл"""
            new_file = open('doc/new_place_id.txt', 'w')

            for i in range(len(lines_place_id)):    
                get_url = base_url + get_res + key + f"&place_id={lines_place_id[i]}"
                # print(get_url)
                res_get = requests.get(get_url)    
                print(f'Status code = {res_get.status_code}')
                if res_get.status_code != 200:
                    print(f'Обьект с place_id: {lines_place_id[i]} не существует')   
                    locations_not_exist.append(lines_place_id[i])
                else:
                    print(f'Обьект с place_id: {lines_place_id[i]} существует: {res_get.text}')      
                    locations_exist.append(lines_place_id[i])
                    """Записываем существующие place_id в файл"""
                    new_file.write(f'{lines_place_id[i]}\n')

            new_file.close()

            print(f"Локации которые существуют: {locations_exist}")        
            print(f"Локации которые не существуют: {locations_not_exist}")

        except:
            print('При получении данных произошла ошибка')
        
new_place = NewLocation()
new_place.create_new_location()
