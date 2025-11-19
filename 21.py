#Python Program Using map, filter, and lambda Functions
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = list(map(lambda x: x * x, arr))
result = list(filter(lambda x: x % 4 == 0, squares))
print("Squares:", squares)
print("Filtered (multiples of 4):", result)
