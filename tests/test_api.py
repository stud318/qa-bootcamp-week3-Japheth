import requests

API_URL = "https://api.practicesoftwaretesting.com"

def test_get_products_status_and_total():
    response = requests.get(f"{API_URL}/products", timeout=10)
    data = response.json()
    
    assert response.status_code == 200
    assert isinstance(data["total"], int)
    assert data["total"] > 0

def test_first_product_has_name_and_price():
    response = requests.get(f"{API_URL}/products", timeout=10)
    data = response.json()
    
    first_product = data["data"][0]
    assert "name" in first_product
    assert "price" in first_product
    assert first_product["name"] != ""