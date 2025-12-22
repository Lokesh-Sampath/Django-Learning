import requests
import json 

endpoint = "http://127.0.0.1:8000/api/products/13442"
response = requests.get(endpoint)
print(response.json())  