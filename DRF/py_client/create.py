import requests
import json 

endpoint = "http://127.0.0.1:8000/api/products/"
headers = {
    "Authorization" : "Bearer ab7140cd675eb13c0296738178772b61a905a4ec"
}
data = {
    "title" : "Hello from item 2",
    "price" : "31.99"
}
response = requests.post(endpoint, json=data,headers=headers)
print(response.json())  