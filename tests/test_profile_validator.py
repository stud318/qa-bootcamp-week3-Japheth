import pytest
from profile_validator import is_notified

# Data for our tests
test_users = [
    ({"id": 1, "settings": {"notifications": True}}, True),
    ({"id": 2, "username": "bob"}, False), # No settings
    ({"id": 3, "settings": {}}, False), # Empty settings
    ({"id": 4, "settings": {"notifications": False}}, False) # My own case
]

@pytest.mark.parametrize("user, expected", test_users)
def test_is_notified(user, expected):
    assert is_notified(user) == expected