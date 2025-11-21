# Contribution Technique - Sum of all Subarray Sums

n = int(input())
arr = list(map(int, input().split()))

total_sum = 0

for i in range(n):
    total_sum += arr[i] * (i + 1) * (n - i)

print(total_sum)
