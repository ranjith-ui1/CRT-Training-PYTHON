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
    print(dict[key],end=" ")