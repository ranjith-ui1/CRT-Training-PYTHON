n = int(input())
arr = list(map(int, input().split()))

max_ending = arr[0]
min_ending = arr[0]
answer = arr[0]

for i in range(1, n):
    num = arr[i]

    if num < 0:
        max_ending, min_ending = min_ending, max_ending

    max_ending = max(num, max_ending * num)
    min_ending = min(num, min_ending * num)

    answer = max(answer, max_ending)

print(answer)