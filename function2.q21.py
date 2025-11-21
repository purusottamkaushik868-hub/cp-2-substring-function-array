nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
squares = list(map(lambda x: x ** 2, nums))
filtered = list(filter(lambda x: x % 3 == 0, squares))
print("Squares:", squares)
print("Filtered (multiples of 3):", filtered)
