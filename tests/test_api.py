import requests

API_URL = "https://api.practicesoftwaretesting.com"

def test_get_products_returns_200_and_valid_data():
    response = requests.get(f"{API_URL}/products", timeout=10)
    assert response.status_code == 200

    data = response.json()
    assert "data" in data
    assert len(data["data"]) > 0
    assert "name" in data["data"][0]