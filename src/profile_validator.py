# 1. Three test users (represented as dictionaries)
test_user_1 = {
    "id": 1,
    "username": "alice",
    "settings": {"notifications": True}
}

test_user_2 = {
    "id": 2,
    "username": "bob"
    # no settings key at all
}

test_user_3 = {
    "id": 3,
    "username": "charlie",
    "settings": {}
    # settings key exists, but notifications is missing
}

# 2. The is_notified function
def is_notified(user):
    # Use .get() with a default empty dictionary to handle missing settings.
    # Then use .get() again to return False if notifications is missing.
    return user.get("settings", {}).get("notifications", False)

# 3. Run and print
print("User 1:", is_notified(test_user_1)) # Should print True
print("User 2:", is_notified(test_user_2)) # Should print False
print("User 3:", is_notified(test_user_3)) # Should print False