# Function to print all subarrays
def print_all_subarrays(arr, n):
    for i in range(n):          # Start index
        for j in range(i, n):   # End index
            for k in range(i, j + 1):   # Print elements from i to j
                print(arr[k], end=" ")
            print()  # New line after each subarray

# Taking input
n = int(input())
arr = list(map(int, input().split()))

# Function call
print_all_subarrays(arr, n)
