
#Sets 
#Description: Unordered collection of unique items. Fast membership tests.

s = {1, 2, 3, 3}
print(s) # {1,2,3}
print(2 in s)
# set operations
a = {1,2,3}
b = {3,4,5}
print(a.union(b))
print(a.intersection(b))

# Using curly braces
my_set = {"apple", "banana", "cherry"}
print(my_set)

# Using the set() constructor (useful for creating an empty set or from an iterable)
empty_set = set()
another_set = set(["cat", "dog", "elephant"])
print(another_set)