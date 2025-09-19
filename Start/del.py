import requests

url = "https://reqres.in/api/users/1"

headers = {
    "x-api-key": "reqres-free-v1"
}

def delete(url, headers):
    result = requests.delete(url, headers=headers)
    print(result.text)
    print(result.status_code)
    return result       

delete(url, headers)