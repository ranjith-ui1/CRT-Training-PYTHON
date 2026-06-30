n = int(input())
arr = list(map(int, input().split()))

count = 0
mx = 0

for x in arr:
    if x > mx:
        count += 1
        mx = x

print(count)