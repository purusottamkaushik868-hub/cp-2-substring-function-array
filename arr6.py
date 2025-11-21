A = [1, 2, 3, 4]
even = sum(1 for x in A if x % 2 == 0)
odd = len(A) - even
print(abs(even - odd))
