
# 04 - Lists 
#Description: Ordered, changes(mutable), collection.

"In Python, a list is a fundamental, built-in data structure used to store an ordered collection" 
"of items. It is a versatile and commonly used data type," 
"characterized by the following key features:"
#Ordered: The items in a list maintain a specific order, and this order is preserved unless explicitly changed.
#Changeable (Mutable): You can modify the contents of a list after it has been created. This means you can add, remove, or change individual elements.
#Allows Duplicate Values: Lists can contain multiple occurrences of the same item.
#Indexed: Each item in a list has an assigned index, starting from 0 for the first item. This allows for direct access to individual elements using their index. Negative indexing can also be used to access elements from the end of the list (e.g., -1 for the last item).
#Heterogeneous: Lists can store elements of different data types within the same list, including numbers, strings, booleans, other lists, and custom objects.

# 04_lists.py
fruits = ['apple', 'banana', 'cherry']
fruits.append('date')
print(fruits[0]) # apple
print(fruits[-1]) # date
fruits[1] = 'blueberry'
print(len(fruits))
for i, f in enumerate(fruits):
   print(i, f)