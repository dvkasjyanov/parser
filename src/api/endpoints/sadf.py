from pprint import pprint
import requests

# niger = requests.get('http://127.0.0.1:8000/optimization/null_field')

# print(niger.json())


data = {"rtv_id": 1, "stage": "HR Interview"}
niger = requests.post("http://localhost:8000/technical/update_stage", json=data)
print(niger.json())