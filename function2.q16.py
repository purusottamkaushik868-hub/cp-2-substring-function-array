def fun(a):
    return a % 2 == 0

sequence = [10, 15, 22, 33, 40, 51, 60]
filtered = list(filter(fun, sequence))
print(filtered)




def doraemon(arr):
    n = len(arr)
    max_len = 0

    # Loop through all subarrays
    for i in range(n):
        min_val = arr[i]
        max_val = arr[i]
        seen = set()

        for j in range(i, n):
            # If duplicate element found, break (cannot form continuous sequence)
            if arr[j] in seen:
                break
            seen.add(arr[j])

            # Update min and max
            min_val = min(min_val, arr[j])
            max_val = max(max_val, arr[j])

            # Check if subarray [i..j] can form a continuous sequence
            if max_val - min_val == j - i:
                max_len = max(max_len, j - i + 1)

    return 


arr = list(map(int, input("Enter elements of array: ").split()))
print(doraemon(arr))  # Output: 6
