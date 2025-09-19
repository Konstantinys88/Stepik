import requests

"""Запрос персонажей которые снимались в фильмах с Дарт Вейдером"""
def characters_in_the_Darth_Vader_movies():
    url = 'https://swapi.dev/api/people/4/'
    res_get = requests.get(url)    
    assert 200 == res_get.status_code
    print("Запрос инофрмации о Дарт вейдере успешный")
    dart_info = res_get.json()
    api_films = dart_info.get('films') #Получаем Api фильмов с Дарт Вейдеом
    # print(api_films)

    """Получаем информацию о фильмах и записываем api персонажей в список"""
    character_api = []
    for i in api_films:
        films_info = requests.get(i)    
        assert 200 == films_info.status_code
        films_info_json = films_info.json()
        api_character = films_info_json.get('characters')
        character_api += list(api_character) #Записываем только уникальные Api
    # print(len(character_api))
  
    character_api_set = list(set(character_api))
    # print(len(character_api_set))

    """Получаем информацию о каждом персонаже и записываем в файл"""
    character_names_file = open('character_names_swapi.txt', 'w')
    for i in character_api_set:
        character_info = requests.get(i)    
        assert 200 == character_info.status_code
        character_info_json = character_info.json()
        character_name = character_info_json.get('name')
        character_names_file.write(f'{character_name}\n')
        print(character_name)

    character_names_file.close()

characters_in_the_Darth_Vader_movies()