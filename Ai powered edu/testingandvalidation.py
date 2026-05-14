import requests

response = requests.post(
    "http://127.0.0.1:8000/predict",
    params={
        "math": 60,
        "science": 55,
        "attendance": 80
    }
)

print(response.json())