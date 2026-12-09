import requests

endpoint = "http://127.0.0.1:8000/product/3/"
response = requests.get(endpoint)
print(response.json())
print(response.status_code)

