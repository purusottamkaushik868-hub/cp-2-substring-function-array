arr = list(map(int, input().split()))
ans = list(filter(lambda x: x > 60, arr))
print(ans)
