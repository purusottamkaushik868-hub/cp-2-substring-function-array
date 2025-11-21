A = input().strip()
B = int(input().strip())

ch = chr(B)  # Convert ASCII code to character

if ch in A:
    print(A.index(ch))  # index() gives the first (leftmost) occurrence
else:
    print(-1)  # if not found
