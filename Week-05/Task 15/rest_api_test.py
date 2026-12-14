import requests
import json

url = "https://httpbin.org/post"

routers = ["R1", "R2", "R3"]

for router in routers:
    filename = f"{router}_Config.json"

    with open(filename, "r") as file:
        config = json.load(file)

    response = requests.post(url, json=config)

    print("\nRouter:", router)
    print("Status Code:", response.status_code)
    print("Configuration Sent:", response.json()["json"])