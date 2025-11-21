T = int(input())  # number of strings

for _ in range(T):
    S = input().strip()
    if S == S[::-1]:   # check if string equals its reverse
        print(1)
    else:
        print(0)
