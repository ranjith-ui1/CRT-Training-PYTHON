n = int(input())
r = int(input())

if r == 0:
    print(0)
else:
    while n >= 10:
        n = sum(int(d) for d in str(n))
    print(n)