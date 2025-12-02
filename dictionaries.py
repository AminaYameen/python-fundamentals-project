
# A dictionary is a built-in data structure used to store collections of data in key-value pairs.

# Creating a dictionary
person = {
    "name": "Alice",
    "age": 30,
    "role": "Engineer"
}

# Accessing a value using its key
print(person["name"]) # Output: Alice
print(person.get("age")) # Output: 30

# Adding a new key-value pair
person["email"] = "alice@example.com"
print(person["email"])

# Modifying an existing value
person["age"] = 31

# Removing a key-value pair
del person["role"]
