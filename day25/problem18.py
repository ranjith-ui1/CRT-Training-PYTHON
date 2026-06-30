a = int(input())
b = int(input())

res = []

for i in range(a, b + 1):
    if str(i) == str(i)[::-1]:
        res.append(str(i))

print(" ".join(res) if res else "No Palindromes")