# Defining a basic function
def greet_user(first_name, last_name):
    print(f"Hi {first_name} {last_name}!")
    print("Welcome aboard")

print("Start")
greet_user("Japheth", "Kiplagat")
greet_user("Sharon", "Nyamongo")
print("Finish")

# Using keyword arguments
def calculate_cost(total, shipping, discount):
    print(f"Total: {total + shipping - discount}")

calculate_cost(50, shipping=5, discount=10)

# Return statements
def square(number):
    return number * number

result = square(3)
print(result)