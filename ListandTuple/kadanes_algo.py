'''
kadane's algorithm:Max sub arrays problems

arr = [2,-1,3,-2,4]

find the contigious sub arrat wih max sum

sub array: [-1,3,-2] right
           [2,3] invalid
subarrays      sum
[2]             2
[2,-1]          1
[2,-1,3]        4
[2,-1,3,-2]     2
[2,-1,3,-2,4]   6

i = 1
[-1]            1
[-1,3]          2
[-1,3-2]        0


kadene's algorithn Main idea

At every element we decide:

Two choices:
1.continue previous subarray
           (or)
2.start a new subarray

current_sum = -5
next_element = 10

-5+10 = 5 #discarding the previous(-ve)
next == 10

arr = [2,-1,3,-2,4]

#current_sum = 2
#max_sum = 2
#index:1
#    -1
#choice-1: extend the array
#2+(-1) = 1-
#choice-2: start a new array
#-1

current_sum = arr[0]
max_sum = arr[0]
#current_sum=2
max_sum=current_sum
for i in range(1,5):
    current_sum=max(arr[i],current_sum+arr[i])
    max_sum=max(max_sum,current_sum)
print(max_sum)
'''
'''
Problem: Maximun Minning Streak A cricket player gains or 1oses points in each match.
Positive + Mon points
Negative + lost points
Maximum score
Starting index
Ending indexExample
Input:
scores = [-2, 4, 1, 5, 3, 2]
Output:
Maximum Score =8
Start Index =1
End Index =3

Subarray:
'''
'''
scores = [-2, 4, -1, 5, -3, 2]

max_sum = scores[0]
current_sum = scores[0]

start = 0
end = 0
temp_start = 0

for i in range(1, len(scores)):
    if current_sum + scores[i] < scores[i]:
        current_sum = scores[i]
        temp_start = i
    else:
        current_sum += scores[i]

    if current_sum > max_sum:
        max_sum = current_sum
        start = temp_start
        end = i

print("Maximum Score =", max_sum)
print("Start Index =", start)
print("End Index =", end)
                                                      #print(scores[start:end+1])
print("Subarray = ", end="")
for i in range(start, end + 1):
    print(scores[i], end=" ") 
    ''' 
'''
problem-5
Maximum product subarray

input:[2,3,-2,4]
output:6    2*3
print(index)

'''

scores = [2,3,-2,4]
max_product = scores[0]
current_product = scores[0]

start = 0
end = 0
temp_start = 0

for i in range(1, len(scores)):
    if current_product + scores[i] < scores[i]:
        current_product = scores[i]
        temp_start = i
    else:
        current_product = current_product*scores[i]
    

    if current_product > max_product:
        max_product = current_product
        start = temp_start
        end = i

print(max_product)
print(scores[start:end+1])


