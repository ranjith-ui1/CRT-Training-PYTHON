'''
*Problem Statement
Given an integer array of size N,
find the count of elements whose value is
greater than all of its prior elements
The first (1St) element is always considered in the count.

Example:
Input: arr = {7,4,8,2,9}
Output: 3
Explanation: 7 (first element)
8 (>7), and 9 (>8, >7, >4, >2)
meet condition
'''  
arr = [7,4,8,2,9]
  #  0,1,2,3,4
count = 1

max_so_far = arr[0]

for i in arr[1:]:
    if i > max_so_far:
        count +=1
    max_so_far = i    
print(count)


n = int(input())
arr = list(map(int,input().split()))
count =1
max_so_far = arr[0]
for i in range(1,n):
    if arr[i] > max_so_far:
        count +=1
        max_so_far = arr[i]
print(count)  