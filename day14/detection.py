#Missing Badge Detection
n = int(input())

ids = list(map(int, input().split()))

freq = {}

for x in ids:
    if x in freq:
        freq[x] += 1
    else:
        freq[x] = 1

result = []

for key in freq:
    if freq[key] == 1:
        result.append(key)

result.sort()

for x in result:
    print(x, end=" ")