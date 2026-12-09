import requests

endpoint = "http://127.0.0.1:8000/product/"
response = requests.post(endpoint, json={'name': 'Pasteque', 'content': 'Fruit juste', 'price': 4.1})
print(response.json())
print(response.status_code)

