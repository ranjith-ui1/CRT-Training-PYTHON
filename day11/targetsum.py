n = int(input())
arr = list(map(int, input().split()))
k = int(input())

target = 15
left = 0
right = len(arr)-1
while left < right:
    A = arr[left] + arr[right]
    if A == target:
        print("Pair is found",arr[left],arr[right])
        break
    elif A < target:
        left +=1
    else:
        right -=1
print(arr)