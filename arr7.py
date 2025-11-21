A = [1, 2, 3, 4, 5]
odd = [x for x in A if x % 2 != 0]
even = [x for x in A if x % 2 == 0]
print(*odd)
print(*even)
