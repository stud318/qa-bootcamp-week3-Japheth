# Creating a dictionary
customer = {
    "name": "Japheth",
    "age": 30,
    "is_verified": True
}

# Accessing values using keys
print(customer["name"])
print(customer.get("birthdate", "Jan 1 1990")) # Using .get() with a default value

# Updating values
customer["name"] = "Japheth Kiplagat"
print(customer["name"])

# Adding a new key-value pair
customer["city"] = "Nairobi"
print(customer["city"])