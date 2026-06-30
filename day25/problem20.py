n = int(input())

digits = str(n)
power = len(digits)

total = sum(int(d) ** power for d in digits)

if total == n:
    print("Armstrong")
else:
    print("Not Armstrong")