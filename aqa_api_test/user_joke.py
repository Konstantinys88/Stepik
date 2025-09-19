import requests

class UserJokes():
    """Создание новой шутки"""
    def __init__(self):
        pass

    def fetch_catigoryes(self):
        try:
            """Получаем все категории"""
            url_catigoryes = "https://api.chucknorris.io/jokes/categories"
            get_catigoryes = requests.get(url_catigoryes)
            json_categoryes = get_catigoryes.json()
            assert 200 == get_catigoryes.status_code
            print(f'Список доступных категорий: {json_categoryes}')
            return json_categoryes
        except:
            print("Произошла ошибка при получении категорий")        

    def request_category(self):
        """Запрашиваем у пользователя категорию шутки."""
        try:
            while True:
                category = input('Введите категорию для шутки (или введите "exit" для выхода): ').strip().lower()
                if category.lower() == 'exit':
                    break
                if category != '':
                    return category
                else:
                    print("Вы ничего не ввели. Попробуйте снова.")
        except:
            print('Что-то пошло не так мы уже работаем над этим!')                    

    def requst_joke(self):
        """Получаем список категории и категорию пользователя"""
        try:
            categoryes = self.fetch_catigoryes()
            user_category = self.request_category()
            if user_category not in categoryes:
                print("Вашей категории нет в списке доступных!")
                return
            else:
                url = f'https://api.chucknorris.io/jokes/random?category={user_category}'
                get_requsts_joke = requests.get(url)
                print(f"Шутка из категории {user_category} получена.")
                joke_obj = get_requsts_joke.json()
                assert 200 == get_requsts_joke.status_code
                joke_value = joke_obj.get("value")
                print(f'Шутка из категории {user_category}: {joke_value}')
        except:
            print('Произошла ошибка при обработке запроса!')

user_joke = UserJokes()
user_joke.requst_joke()
