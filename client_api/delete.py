import requests

id = input('Entre the if of product that you want to delete : ')
endpoint = f"http://127.0.0.1:8000/product/{id}/delete"
response = requests.delete(endpoint)
print(response.status_code)
