#problem:34
#Move zeroes to the end of the list
#input:[1,0,4,-2,0]
#output:[1,4,-2,0,0]
arr = [1, 0, 4, -2, 0]

left = 0
right = len(arr) - 1

for right in range(len(arr)):
    if arr[right] != 0:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1

print(arr)
