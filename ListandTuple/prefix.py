'''
Prefix Sum: one of the most important technique
used to solve sub array problems
1.Fast range sum queries
2.Optimization
3.sliding window's alternative
4.sub array problems
5.competitive programming

It reduces the repeated calculations and
improves the time complexity

what is prefix sum?
stores the cummulative sum of the elements
from the beginning of the array to every index

arr = [a0,a1,a2,a3....]

then:
prefix[i]:arr[0]+arr[1]+arr[2]+...arr[i]
'''
'''
#problem:
arr = [2,4,1,7,3]
#      0 1 2 3 4
#find the sum from index 1 to 3
#4+1+7 = 12
sum=0
sum=arr[1]+arr[2]+arr[3]
print(sum)
'''
'''
arr = [2,4,1,7,3]
sum = 0
left = 1
right = 3
for i in range(left,right+1):
    sum += arr[i]
print(sum)
'''
#prefix sum --> 

#arr = [2,4,1,7,3]
#       0 1 2 3 4
#calculate the prefix:

#index    arr[i]     prefix[i]
#0         2          2
#1         4          2+4=6
#2         1          6+1=7
#3         7          7+7=14
#4         3          14+3=17

#prefix[i] = [2,6,7,14,17]
#prefix[0] = 2 sum from 0 to 0
#prefix[1] = 6 sum from 0 to 1
#prefix[2] = 7 sum from 0 to 2
#prefix[3] = 14 sum from 0 to 3
#prefix[4] = 17 sum from 0 to 4

#prefix sum formula:
#sum = prefix[R]-prefix[L-1]

#find the sum from index 1 to 3
#arr = [2,4,1,7,3]
#R = 3
#L = 1
#sum = 0
#sum = prefix[3]-prefix[1-1]
#sum = 14-2
#4+1+7=12
#prefix[i]=prefix[i-1]+arr[i]
'''
arr = [2,4,1,7,3]
#      0 1 2 3 4
n = len(arr)

#create a prefix array
prefix = [0]*n

prefix[0] = arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
L = 1
R = 3
if L == 0:
    answer = prefix[R]
else:
    answer = prefix[R]-prefix[L-1]
print(answer)
'''
#Find the multiple range queries
#1-4 sum
#2-5
#0-3
#all queries in a single program
arr = [2,4,1,7,3,9]
#      0 1 2 3 4
n = len(arr)

#create a prefix array
prefix = [0]*n

prefix[0] = arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
list = [(1,4),(2,5),(0,3)]
for L,R in list:
    if L == 0:
     answer = prefix[R] 
else:
    answer = prefix[R]-prefix[L-1]
print(answer)



#problem-3
#Find the equilibrium index using prefix sum
arr = [1,3,5,2,2]
#      0 1 2 3 4
#Left sum = 1 + 3 = 4     prefix[i-1]
#Right sum = 2 + 2 = 4    total_sum - prefix[i]

#left sum == right sum

#print equilibrium index
#index = 2

n = len(arr)

prefix = [0]*n
prefix[0] = arr[0]
for i in range(1,n):
    prefix[i]=prefix[i-1]+arr[i]
print(prefix)
for i in range(1,n):
   prefix[i]=prefix[i-1]+arr[i]
total_sum = prefix[-1]
for i in range(n):
   
    if i == 0:
      left_sum = 0
    else:
      left_sum = prefix[i-1]
    right_sum = total_sum - prefix[i]
   
    if left_sum == right_sum:
      print("Equlibrium index",i)
      