n = int(input())
arr = list(map(int, input().split()))

product = 1
found = False

for x in arr:
    if x != 0:
        product *= x
        found = True

print(product if found else 0)