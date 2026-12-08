import requests

# Adding timeout to prevent hanging
response = requests.get("https://api.practicesoftwaretesting.com/products", timeout=10)
data = response.json()

print(f"Status Code: {response.status_code}")
print(f"Total Products: {data['total']}")