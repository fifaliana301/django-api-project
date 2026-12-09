import requests

endpoint = "http://127.0.0.1:8000/product/3/update"
response = requests.put(endpoint, json={'name': 'Banana', 'content': 'Fruit tropical', 'price': 3.5})
print(response.json())
print(response.status_code)

