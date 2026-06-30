from collections import Counter

s = input()

c = Counter(s)
m = max(c.values())

ans = min(ch for ch in c if c[ch] == m)

print(ans)