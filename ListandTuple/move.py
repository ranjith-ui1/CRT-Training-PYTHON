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
print(result)