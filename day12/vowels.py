t = int(input())
for _ in range(t):
    s = input()
    count = 0

    for ch in s:
        if ch in "aeiouAEIOU":
            count +=1
    print(count)