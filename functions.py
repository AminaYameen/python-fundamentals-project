# Definition
def greet_user(name): # 'name' is a parameter
    """This function greets the user by name.""" # Docstring (optional comment about the function)
    message = f"Hello, {name}!"
    return message # The return statement sends a value back to where the function was called

# Calling the function
greeting = greet_user("Bob") # Passing "Bob" as an argument
print(greeting) # Output: Hello, Bob!