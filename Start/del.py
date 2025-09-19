import requests
import json

url = "https://reqres.in/api/users/1"

headers = {
    "x-api-key": "reqres-free-v1"
}

def delete(url, headers):
    result = requests.delete(url, headers=headers)
    print(result.text)
    print(result.status_code)
    return result       

# delete(url, headers)


def get():

    url = "https://dog.ceo/api/breed/hound/images"

    result = requests.get(url)
    # print(result.text)
    res = result.json()
    # print(res)
    mas = res.get('message')
    # print(mas)
    # print(len(mas))
    count = 0
    for i in mas:
        if 'hound-english' in i:
            count += 1
            
    print(count)       





get()