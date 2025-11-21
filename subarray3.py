# Input
n = int(input())
arr = list(map(int, input().split()))
L, R = map(int, input().split())

# Since indexing in Python is 0-based, convert L and R
L -= 1
R -= 1

# Calculate sum from L to R (inclusive)
result = sum(arr[L:R+1])

# Output
print(result)

