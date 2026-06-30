n = int(input())
arr = list(map(int, input().split()))
k, x = map(int, input().split())

arr.sort(key=lambda v: (abs(v - x), v))

result = sorted(arr[:k])

print(*result)