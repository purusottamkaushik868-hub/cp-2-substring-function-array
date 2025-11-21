A = [1, 5, 9, 1]
B = 5
print(1 if B in A else 0)
A = [1, 2, 3, 4]
even = sum(1 for x in A if x % 2 == 0)
odd = len(A) - even
print(abs(even - odd))
