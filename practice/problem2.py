'''
problem statement:
A chocolate factory is packing chocolates into packets.
the chocolate packets represents an array
of N integer
values.find the empty packets
(0) and push them to the end of the conveyor
belt (array).

Example:
Input: N = 8, arr = [4,5,0,1,9,0,5,0]
Output: 4,5,1,9,5,0,0,0
'''
n = int(input())
arr = list(map(int,input().split()))
l = 0
#r = len(arr) -1
#while l > r:
for r in range(n):
    if arr[l] !=0:
        arr[l],arr[r] = arr[r],arr[l]
        l +=1
print(arr)