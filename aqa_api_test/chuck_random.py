import requests

url = 'https://api.chucknorris.io/jokes/random'
print(url)

get_requsts_chack_api_random = requests.get(url)
print(f"Статус код: {get_requsts_chack_api_random.status_code}")
# assert 200 == get_requsts_chack_api_random.status_code

if get_requsts_chack_api_random.status_code == 200:
    print("OK")
else:
    print("Все пропало")

get_requsts_chack_api_random.encoding = 'utf-8'

# print(get_requsts_chack_api_random.text)