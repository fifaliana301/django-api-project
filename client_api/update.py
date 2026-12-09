import requests

endpoint = "http://127.0.0.1:8000/product/6/update"
response = requests.put(endpoint, json={'name': 'Ananas', 'content': 'Fruit tropical', 'price': 3.5})
print(response.json())
print(response.status_code)

