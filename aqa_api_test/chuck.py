import requests

class TestNewJoke():
    """Создание новой шутки"""
    def __init__(self):
        pass
        
    def test_create_random_joke(self):
        """Создание случайной шутки"""
        url = 'https://api.chucknorris.io/jokes/random'
        print(url)

        get_requsts_chack_api_random = requests.get(url)
        print(f"Статус код: {get_requsts_chack_api_random.status_code}")
        assert 200 == get_requsts_chack_api_random.status_code

        if get_requsts_chack_api_random.status_code == 200:
            print("OK")
        else:
            print("Все пропало")

        get_requsts_chack_api_random.encoding = 'utf-8'
        # print(get_requsts_chack_api_random.text)

        check = get_requsts_chack_api_random.json()
        # check_info = check.get("categories")
        # print(check_info)
        # assert check_info == []
        # print('Категория верна')
        check_info_value = check.get("value")
        print(check_info_value)

        # name = "Chuck"
        # if name in check_info_value:
        #     print('Имя есть')
        # else:
        #     print('Имени нет')    

    def test_create_sport_joke(self):
        """Создание случайной шутки"""
        categoru = 'sport'
        url = f'https://api.chucknorris.io/jokes/random?category={categoru}'
        print(url)

        get_requsts_chack_api_random = requests.get(url)
        print(f"Статус код: {get_requsts_chack_api_random.status_code}")
        assert 200 == get_requsts_chack_api_random.status_code

        if get_requsts_chack_api_random.status_code == 200:
            print("OK")
        else:
            print("Все пропало")

        get_requsts_chack_api_random.encoding = 'utf-8'
        # print(get_requsts_chack_api_random.text)

        check = get_requsts_chack_api_random.json()
        check_info = check.get("categories")
        print(check_info)
        # assert check_info == []
        # print('Категория верна')
        check_info_value = check.get("value")
        print(check_info_value)

        # name = "Chuck"
        # if name in check_info_value:
        #     print('Имя есть')
        # else:
        #     print('Имени нет')            


joke = TestNewJoke()
# random_joke.test_create_random_joke()
joke.test_create_sport_joke()