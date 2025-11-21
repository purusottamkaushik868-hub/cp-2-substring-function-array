# Input
n = int(input())
arr = list(map(int, input().split()))

# Loop to generate all subarrays and print their sums
for i in range(n):          # start index
    current_sum = 0
    for j in range(i, n):   # end index
        current_sum += arr[j]
        print(current_sum)
