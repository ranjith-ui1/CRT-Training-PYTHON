t = int(input())

for _ in range(t):
    n = int(input())
    arr = list(map(int, input().split()))

    drops = 0

    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1

    print("YES" if drops <= 1 else "NO")