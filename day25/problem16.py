from math import factorial

n = int(input())

if n % 2 == 1:
    print(factorial(n + 1))
else:
    print(factorial(n // 2))