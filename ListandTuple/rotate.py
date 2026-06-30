#problem:30
#Rotate list by k positions
#given a list and k integers,rotate the 
# list to the left by k positions
#Example:
#input:[1,2,3,4,5]
#k = 2
#output:[3,4,5,1,2]
'''
n = int(input())                                           
a = list(map(int, input().split()))
k = int(input())

k %= n  # Handle cases where K > N                              #k = k%n  ==> 7%5 ==>2

rotated = a[-k:] + a[:-k] if k !=0 else a                           # a[-k:] ==> [4,5]
print(*rotated)                                                     # a[:-k] ==> [1 2 3]
                                                          # result = a[-k:] + a[:-k]
                                                          #        = [4,5] + [1,2,3]
                                                          #        = [4,5,1,2,3]
'''
n = int(input())                                           
a = list(map(int, input().split()))
k = int(input())

for i in range(k):
    first = a.pop(0)
    a.append(first)
print(*a)