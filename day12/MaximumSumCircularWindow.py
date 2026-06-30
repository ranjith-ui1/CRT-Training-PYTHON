t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    ext = arr + arr[:k - 1]

    curr = sum(ext[:k])
    ans = curr

    for i in range(k, n + k - 1):
        curr += ext[i] - ext[i - k]
        ans = max(ans, curr)

    print(ans)