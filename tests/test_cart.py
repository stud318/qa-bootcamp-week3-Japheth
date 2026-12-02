import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

PRODUCT_ID = "01M8VA15E6R18CFF4N85FWVDX1"


def test_adding_a_product_to_cart_works(cart):
    # Add a product to the cart
    add_response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 1
        },
        timeout=10
    )

    assert add_response.status_code == 200
    assert add_response.json()["result"] == "item added or updated"

    # Retrieve the cart and verify the product was added
    get_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert get_response.status_code == 200

    cart_items = get_response.json()["cart_items"]

    assert any(
        item["product_id"] == PRODUCT_ID and item["quantity"] == 1
        for item in cart_items
    )
    

def test_missing_quantity_is_rejected(cart):
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID
        },
        headers={"Accept": "application/json"},
        timeout=10
    )

    # print(f"Cart ID: {cart}")
    # print(f"Status code: {response.status_code}")
    # print(f"Response body: {response.text}")

    assert response.status_code == 422
    assert "quantity" in response.text.lower()
