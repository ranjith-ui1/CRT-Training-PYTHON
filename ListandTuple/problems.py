'''
problem-1:sum of the elements

given a list of integers,find the sum

problem -2 find the maximum element
find max?


                                                   first assume = b[0]
                                                    |
                                                  traverse over the list
                                                     |
                                                    compare max with remaining elements
                                                     |
                                                     update the max
                                                      |
                                                      print(max)


problem - 3: count the even numbers in a list

problem - 4: Reverse the list

problem - 5: Remove the duplicates            
input:[5,6,1,7,7,8] 
ouput[5,6,1,7,8]

problem - 6: find the second largest number
a = [10,40,80,90,30]
largest = 80

problem - 7: check if list is sorted
'''
'''
a = [1,2,3,4,5]
# i=  0,1,2,3,4
total = 0
for i in a:
    total +=i
print(total)
#time complexity: O(n)


b = [10,50,90,40]
# i=  0, 1, 2, 3
max = b[0]

for i in b:
    if i > max:
       max = i

print(max)

n = [1,2,3,4,5,6,7,8,9,10]
# i= 0,1,2,3,4,5,6,7,8,9
#ouput:5
count = 0
for i in n:
    if i % 2 == 0:
        count +=1
print(count)

N = [1,2,3,4]
#N = [4,3,2,1]

print(N[::-1])
'''
'''
R = [5,6,1,7,7,8]

R.remove(7)
print(R)
'''
'''
R = [5,6,1,7,7,8]
#i = 0,1,2,3,4,5
result = []

for i in R:
    if i not in result:
        result.append(i)
print(result)
'''
'''
a = [10,40,80,90,30]
#largest = 80
largest = float('-inf')
second_largest = float('inf')
for num in a:

    if num>largest:
     second_largest = largest
     largest = num
    elif  num>second_largest and num != largest:
     second_largest = num
print(largest)
print(second_largest)
'''
'''
a.sort()
print(a[-2])
'''
'''
a = [10,40,80,90,30]

b = sorted(a)
print(b)
'''
'''
is_sorted =True
for i in range(len(b)-1):
        if a[i] > a[i+1]:
            is_sorted = False
            break
print(is_sorted)
'''

#problem -8:
#Find the largest odd number:

#Example:
#input:[1,2,4,6,9]
#output:9
'''
a =[1,2,4,6,9]
max = 0
for i in a:
    if i % 2 !=0:
       max<i
       max = i
print(i)
'''
#problem -9:
#Create a list of squares
'''
a = [1,2,3,4]
b = [] 
#ouput = [1,4,9,16]
for i in a:
     b .append(i*i)
print(b)
'''
'''
#problem -10:
#check whether the given key exist in the list
b = [10,20,30,40]

key = 30
found = False
#output:element found
for i in b:
    key == b
    if i == key:
       found = True
       break
if found:
       print("Element is found") 
else:
     print("Element is not not found")
'''

#problem -11:
#find the common elements in both the lists
'''
a = [1,2,3,4,5]
b = [3,4,5,6,7]

#common  elements: 3,4,5
a == b
for i in a:
    if i in b:
      print(i)
'''
'''
#problem -12:
#swap the first and last elements in a list

#input:[1,2,3,4,5]
#output:[5,2,3,4,1]
a = [1,2,3,4,5]
a[0],a[-1] = a[-1],a[0]
print(a)
'''
'''
#problem -13:
#Find the maximum in a tuple

t = (10,20,30,40)
#output:40
max = 0   #10,20,30,40.
for i in t:
    if max > i:
        max = max+i
print(i)
'''
'''
#problem - 14
#Find the avg of the numbers in a list 
#Note: Take the input from the user in a list
n = int(input())
a = list(map(int, input().split()))
avg = 0
for i in a:
      avg += i
      avg = avg/n 
print(avg)
'''
'''
#problem -15:
#find all the odd numbers in a list 
#Note:take the list as input from user

n = int(input())
a = list(map(int, input().split()))

for i in a:
    if i % 2 != 0:
     print(i, end="")
'''

#problem - 15:
#find the sum of the digits of each element in a list

#Example:
#input:[10,20,30,44]
#       1+0,2+0,3+0,4+4
#output:[1,2,3,8]
'''
#n = [10,20,30,40]
#General:123 -->1+2+3:6
a = [1,2,3]
sum=0
for i in a:
    sum += i 
print(sum)
'''
'''
a = [10,20,30,40]
for i in a:
    total = 0
    num = i
    while num > 0:
        total += num % 10 
        num //= 10
    print(total)
'''
'''
#problem :16
#find the smallest even number in a list 

# Traverse list --> check for even cond -->
#track the smallest
n = int(input())
a = list(map(int, input().split()))

minimum = 99999

for i in a:
    if i%2 == 0:
        if i < minimum:
            minimum = i
    print(minimum)
'''
#problem - 17:
#find the number of elements greater then avg
#input:[1,2,3,4,5]
#output:2
'''
n = int(input())
a = list(map(int, input().split()))
avg = 0
for i in a:
      avg += i
      avg = avg/n 
print(avg)
for
'''
'''
a = [1, 2, 3, 4, 5]

avg = sum(a) / len(a)
count = sum(1 for i in a if i > avg)

print(count)
'''
'''
a = [1, 2, 3, 4, 5]

avg = sum(a) / len(a)

count = 0
for i in a:
    if i > avg:
        count += 1

print("Average =", avg)
print("Count =", count)
'''
'''
#problem 18:
#find the difference between largest and smallest number in a list
a = [10, 5, 25, 8, 15]

largest = smallest = a[0]

for num in a:
    if num > largest:                # 10 > 0    #
        largest = num                # 0 = 10
    if num < smallest:               # 10 < 0
        smallest = num               # 0 = 10

difference = largest - smallest

print("Difference:", difference)
'''
'''
#problem -19:
#count the numbers ending with 5
#example:
#input:[25,33,44,65]
#output:2
nums = [25, 33, 44, 65]

count = 0
for num in nums:
    if str(num).endswith('5'):
        count += 1

print(count)
'''
'''
#problem-20:
#Replace the negative numbers with zeroes

#Example:
#input:[1,-2,8,5,-7]
#output:[1,0,8,5,0]
nums = [1, -2, 8, 5, -7]

for i in range(len(nums)):
    if nums[i] < 0:
        nums[i] = 0

print(nums)
'''
'''
#problem-21:
#product of all the elements in a list

#example:
#input:[1,-2,8,5,-7]
#output:[1,0,8,5,0] 

nums = [1, 2, 8, 5, 7]

product = 1
for num in nums:
    product *= num

print(product)
'''
'''
#problem - 23:
#print the elements greater
#than previous element

#input:2 5 3 8 6
#output:5 8
#n = int(input())                           #n = int(input()) 

n = int(input())                            # arr = list (map(int, input().split()))
arr=list(map(int,input().split()))                                 #10 20 30 40 --> #'10','20','30','40'
for i in range(1,n):                                             #[10,20,30,40]
    #i = 1                                   #traverse over the list
                                            #iteration starts from 1(second element)
    if arr[i] > arr[i-1]:                       #for i in range(1,n):
                                            #if arr[i] > arr[i -1]:
        print(arr[i])                                   #print(arr[i],end="")
'''
'''
#problem-24:
#count  the multiples of 3
#input:[3,5,9,12,14]
#output:3 
n = int(input())
a = list(map(int, input().split()))
count = 0
for i in a:
    if i % 3 == 0:
        count +=1
print(count)
'''
'''
#problem-25:
#find the absolute diff between
#first and last element in a list
#input:[10,25,-30,-40]
#output:10-(-40)

n = int(input())
a = list(map(int, input().split()))
difference = abs(abs(a[0])-abs(a[-1]))
print(difference)
'''
'''
#problem:26
#elements which appears only once
#input:[1,2,2,3,4,4]
#output:[1,3]
n = int(input())
a = list(map(int, input().split()))
for i in a:
     if a.count(i) == 1:
      print(i)
'''
'''
#problem:28
#Move all the negative numbers to the left
#given a list of integers,move all the negative 
#to the beginning of the list
#Note: maintain the order

#Example:
#input:[1,-2,3,-4,5]
#output:[-2,-4,1,3,5]
n = int(input())
a = list(map(int, input().split()))
neg = []
pos = []
for i in a:
    if i < 0:
        neg.append(i)
    else:
        pos.append(i)
result = neg + pos
print(*result)                        #unpacKing of list
'''
'''
#problem:29
#find the frequency of the element
#Example:
#input:[1,2,2,3,3,3]
#output:[1,2,3]

n = int(input())
a = list(map(int, input().split()))

dict = {}
for i in a:
    if i in dict:
        dict[i] = dict[i]+1
    else:
        dict[i] = 1
for key in dict:
    print(dict[key],end="")
'''
'''
#problem:30
#Rotate list by k positions
#given a list and k integers,rotate the 
# list to the left by k positions
#Example:
#input:[1,2,3,4,5]
#k = 2
#output:[3,4,5,1,2]
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

k %= n  # Handle cases where K > N

rotated = arr[-k:] + arr[:-k] if k !=0 else arr
print(*rotated)

#alternate method
#for i in range(k):
#first = a.pop(0)
#a.append(first)
#print(*a)
'''
'''
#problem:31

#operations
#swapping
#moves towards the center 

#arr = [1,2,3,5,7,10,11,15]

#Example:
#sum of any two digits should be equal
#to target
n = 5
a = [1,2,3,5,7,10,11,15]         # a[i]+a[j]
target = 15
#1+2 --> 3
#1+3 --> 4
#1+5 --> 6
#1+7 --> 8
#1+10 --> 11
#1+11 --> 12
#1+15 -->16
n = len(a)
#num = 0
for i in range(n):
    for j in range(i+1,n):
        num = a[i]+a[j]
        if num == target:
           print("pair found",a[i],a[j])
'''

a = [1,2,3,5,7,10,11,15]
#    0 1 2 3 4 5  6   7
#    L                 R
   #             = 1 +15 = 16 > target
   #                R---
   #               14 < target 
   #                L++
   #                1 + 11 = 12 < target
   #                2 + 11 = 13 < target
   #                3 + 11 = 14 < target
   #                5 + 11 = 16 > target
   #                5 + 10 = 16 == target
   #                a[1] + a[r]
#   num = a[L]+a[R]
#         target = 15
'''
#Problem:32 Reverse a list
#Note: two pointers approach
#input:[1,2,3,4,5]
#output:[5,4,3,2,1]
arr = [1,2,3,4,5]
#      L       R
left = 0
right = len(arr) - 1

while left < right:
    arr[left],arr[right] = arr[right],arr[left]

    left += 1      # move toward center from left

    right -= 1     # move toward center from right
print(*arr)
print(arr)
'''
'''
#problem:33
#check an array is palindrome
#using two pointers
arr = [1, 2, 3, 2, 1]

left = 0
right = len(arr) - 1

is_palindrome = True

while left < right:
    if arr[left] != arr[right]:
        is_palindrome = False
        break

    left += 1
    right -= 1

print(is_palindrome)
'''
'''
#problem:34
#Move zeroes to the end of the list
#input:[1,0,4,-2,0]
#output:[1,4,-2,0,0]
arr = [1,0,4,-2,0]
left = 0
right = len(arr)-1

for right in range(len(arr)):
    if arr[right] != 0:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1

print(arr)
'''
#problem:35
#Sort the binary :
#Example:
#input:[1,0,0,1,1,0,1]
#output:[0,0,1,1,1,1]
arr = [1,0,0,1,1,0,1]
left = 0
right = len(arr)-1

while left < right:
    while left < right and arr[left] == 0:
        left += 1
    while left < right and arr[right] == 1:
        right -= 1
    if left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
print(arr)