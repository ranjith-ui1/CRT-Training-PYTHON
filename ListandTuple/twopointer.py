arr = [1, 2, 3, 5, 7, 10, 11, 15]
target = 15

left = 0
right = len(arr) - 1

while left < right:
    s = arr[left] + arr[right]

    if s == target:
        print("Pair is found:",arr[left], arr[right])
        break
    elif s < target:
        left += 1      # move toward center from left
    else:
        right -= 1     # move toward center from right