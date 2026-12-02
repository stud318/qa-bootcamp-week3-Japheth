import pytest
import requests
import sqlite3
from pathlib import Path

BASE_URL = "https://api.practicesoftwaretesting.com"


@pytest.fixture
def cart():
    # Setup: create a new cart
    create_response = requests.post(
        f"{BASE_URL}/carts",
        timeout=10
    )

    assert create_response.status_code == 201

    cart_id = create_response.json()["id"]

    # Give the test the cart ID
    yield cart_id

    # Teardown: delete the cart after the test
    delete_response = requests.delete(
        f"{BASE_URL}/carts/{cart_id}",
        timeout=10
    )

    assert delete_response.status_code == 204


@pytest.fixture
def db():
    # Open the SQLite database in read-only mode
    db_path = Path(__file__).resolve().parents[1] / "data" / "shop.db"

    connection = sqlite3.connect(
        f"file:{db_path.as_posix()}?mode=ro",
        uri=True
    )

    # Give the test access to the database connection
    yield connection

    # Close the connection after the test
    connection.close()