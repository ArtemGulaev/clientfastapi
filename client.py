import requests

BASE_URL = "http://127.0.0.1:8000"



response = requests.get(f"{BASE_URL}/about/")
print("ABOUT:", response.json())



response = requests.post(
    f"{BASE_URL}/math/hypotenuse",
    json={"a": 5, "b": 4}
)
print("HYPOTENUSE:", response.json())



response = requests.post(
    f"{BASE_URL}/convert/currency/convert",
    json={
        "from_currency": "USD",
        "to_currency": "EUR",
        "amount": 100
    }
)
print("CURRENCY:", response.json())