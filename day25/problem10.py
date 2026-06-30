n = int(input())
arr = list(map(int, input().split()))
k = int(input())

first = arr[0]
rest = arr[1:]

k %= len(rest)

rest = rest[-k:] + rest[:-k]

print(first, *rest)