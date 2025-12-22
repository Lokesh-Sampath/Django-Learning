import requests
import json 
from getpass import getpass



auth_endpoint = "http://127.0.0.1:8000/api/auth/"
username = input("Enter the username : \n")
password = getpass("Enter your password : \n")

auth_response = requests.post(auth_endpoint, json={'username' : 'cfe', 'password' : password})
# print(auth_response.json())


if auth_response.status_code == 200:
    
    token = auth_response.json()['token']
    print(token)
    headers = {
                        "Authorization" : f"Bearer {token}"
              }
    endpoint = "http://127.0.0.1:8000/api/products/"
    response = requests.get(endpoint,headers = headers)
    
    data = response.json()
    next_url = data['next']
    results = data['results']
    print("next_url",next_url)
    print(response.json())  