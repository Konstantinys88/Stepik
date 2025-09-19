import requests

class Jokes():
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
            return json_categoryes
        except:
            print("Произошла ошибка при получении категорий")
        
    def create_joke(self):
        """Получаем список категории"""
        try:
            categoryes = self.fetch_catigoryes()
            if not categoryes:
                print("Нет доступных категорий!")
                return

            """В цикле проверяем что HTTP-запрос был успешно обработан сервером и предоставляем пользователю запрошенный контент если произошла ошибка сообщаем пользователю что чтото не впорядке"""
            for category in categoryes:
                url = f'https://api.chucknorris.io/jokes/random?category={category}'
                get_requsts_joke = requests.get(url)

                if get_requsts_joke.status_code == 200:
                    print(f"Шутка из категории {category} получена.")
                    joke_obj = get_requsts_joke.json()
                    joke_value = joke_obj.get("value")
                    print(f'Шутка из категории {category}: {joke_value}')
                else:
                    print(f'Что-то пошло не так!')
        except:
            print("Error")
 
joke = Jokes()
joke.create_joke()