import math

A = int(input())
sqrt = int(math.sqrt(A))
if sqrt * sqrt == A:
    print(sqrt)
else:
    print(-1)
