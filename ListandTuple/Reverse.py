#Problem:32 Reverse a list
#Note: two pointers approach
#input:[1,2,3,4,5]
#output:[5,4,3,2,1]
arr = [1, 2, 3, 4, 5]

left = 0
right = len(arr) - 1

while left < right:
    arr[left], arr[right] = arr[right], arr[left]

    left += 1
    right -= 1

print(arr)