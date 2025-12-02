
#Tuples 
#Description: Ordered,can't change(immutable collection) . Use when items should not change.
"In Python, a tuple is an ordered and immutable collection of items. "
"It is one of the four built-in data types used to store collections of data, "
"alongside lists, sets, and dictionaries."

# 05_tuples.py
my_tuple = ("apple", "banana", "cherry", "apple")
print(my_tuple)
coords = (10, 20)
print(coords)
# unpacking
x, y = coords
print(x, y)
# single element tuple needs a comma
single = (5,)
print(type(single))