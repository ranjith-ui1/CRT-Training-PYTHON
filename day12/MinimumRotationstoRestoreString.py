t = int(input())

for _ in range(t):
    s = input().strip()
    n = len(s)

    for i in range(1, n + 1):
        if s[i:] + s[:i] == s:
            print(i)
            break