
#List Comprehensions
#Description: Short, expressive way to create lists.

# 10_list_comprehensions.py
squares = [x*x for x in range(6)]
print(squares)
# with condition
evens = [x for x in range(10) if x % 2 == 0]
print(evens)