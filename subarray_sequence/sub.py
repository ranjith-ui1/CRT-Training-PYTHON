#college
#co
#col
#coll
#colle
#arr = [1,4,5,6,8,9]
#[1]
#[1,4] wrong
#[4,5,6] ---> yes

#subsequence
#elements are skipped
#array selected items
#a[1,4]

#concept         subarray   subsequence
#continuity        yes        no
#skippingallowed   no         yes      
#order             yes        no
#
'''
#example:
# arr =[1,2,4,5,6,7,9,11]
# sub array:[1,2,4]
# sub array:[4,5,6,7,9,11]
#subsequence:[1,2,4,5]

#problem:
# arr = [2,1,5,1,3,2]
# k = 3
# like arr = [2,1,5]  arr = [3,1,2]
# 1. 2 1 5 -->8
# 2. 1 5 1 -->7
# 3. 5 1 3 -->9
# 4. 1 3 2 -->6

arr = [2,1,5,1,3,2]
k = 3
max_sum = 0
for i in range(len(arr)-k+1):
    current_sum = 0
    for j in range(i,i+k):
        current_sum = current_sum + arr[j]
    #print(current_sum)

    if current_sum > max_sum:
       max_sum = current_sum
print(max_sum)
'''
'''
#find the continuous subarray whose sum equals to the target
arr = [1,4,20,3,10,5]
target = 33
arr = [1, 4, 20, 3, 10, 5]
target = 33

for i in range(len(arr)):
    curr_sum = 0

    for j in range(i, len(arr)):
        curr_sum += arr[j]

        if curr_sum == target:
            print("Subarray found:", arr[i:j+1])
            break

        if curr_sum > target:
            break

'''
'''
arr = [1, 4, 20, 3, 10, 5]
target = 33

left = 0
curr_sum = 0

for right in range(len(arr)):
    curr_sum += arr[right]                                            # curr_sum = curr_sum+arr[right]

    # Shrink the window while sum is greater than target
    while curr_sum > target and left <= right:
        curr_sum -= arr[left]                                        #  curr_sum = curr_sum-arr[left]
        left += 1                                                    # left = left + 1    // sum > target
                                                                     #[1]  = 1               sum > target
    # Check if target sum is found                                   #[1,4] = 5              sum > target
    if curr_sum == target:                                           #[1,4,20] = 25          sum > target
        print("Subarray found:", arr[left:right + 1])                #[1,4,20,3] = 28        sum > target
        break                                                        #[1,4,20,3,10] = 38     sum < target
else:                                                                #[4,20,3,10,] = 37     sum < target
    print("No subarray found")                                       #[20,3,10,]   = 33      sum == target
                                                                     
#[1, 4, 20, 3, 10, 5]
# ^              ^
#start          end

#sum = 43 > 33
#remove 1 → sum = 42
#remove 4 → sum = 38
#remove 20 → sum = 18

#Continue...

#Window becomes:
#[20, 3, 10]
#sum = 33 ✓
'''
'''
#problem:3
#find the length of longest 
#continous sub array
#that contains no repeating elements
#Example:
#input:[1,2,3,1,2,3,4]
#output:4

#Example:substring
#input:["abcabcbb"]
#output:3 -->abc

left = 0                                                         #keeping adding the
right = 0                                                        #elements until duplicate found
length = 3                                                       #Brute Force
                                                                #i = 0
                                                                 #[1] = unique
                                                                 #[1,2] = unique
                                                                 #[1,2,3] = unique
                                                                 #[1,2,3,1] = duplicate
                                                                 #lenght = 3
                                                                 #i = 1
                                                                 #[2] = unique
                                                                 #[2,3] = unique
                                                                 #[2,3,1] = unique
                                                                 #[2,3,1,2] = duplicate
                                                                 #i = 2
                                                                 #[3] = unique
                                                                 #[3,1] = unique
                                                                 #[3,1,2] = unique
                                                                 #[3,1,2,1] = duplicate
                                                                 #i = 3
                                                                 #[1] = unique
                                                                 #[1,2] = unique
                                                                 #[1,2,3] = unique
                                                                 #[1,2,3,4] = unique
arr = [1, 2, 3, 1, 2, 3, 4]

seen = {}
left = 0
max_len = 0

for right in range(len(arr)):                                   #0,1,2,3,4,5
                                                                 
    if arr[right] in seen and seen[arr[right]] >= left:        
        left = seen[arr[right]] + 1

    seen[arr[right]] = right
    max_len = max(max_len, right - left + 1)

print(max_len)
                                                         #max_length = 0
                                                         #for i in range(len(arr)): 0 1 2 3 4 5 6
                                                         #seen = set()              0 7
                                                         #    for j in range(i,len(arr)):
                                                         #        if arr[j] in seen
                                                         #           break
                                                         #         seen.add(arr[j])


                                                         #         max_length = max(max_length,j-i+1)
                                                         #    print(max_length)


#using sliding window
arr = [1, 2, 3, 1, 2, 3, 4]

seen = set()                                                   #  #i = 0
                                                                 #[1] = unique
                                                                 #[1,2] = unique
                                                                 #[1,2,3] = unique
                                                                 #[1,2,3,1] = duplicate  r == duplicate(shrink)
                                                                 #lenght = 3
                                                                 #i = 1
                                                                 #[2] = unique           eliminate
                                                                 #[2,3] = unique         eliminate
                                                                 #[2,3,1] = unique       r = r + 1
                                                                 #[2,3,1,2] = duplicate
                                                                 #i = 2
                                                                 #[3] = unique           eliminate
                                                                 #[3,1] = unique         eliminate
                                                                 #[3,1,2] = unique        shrinked(unique)
                                                                 #[3,1,2,1] = duplicate
                                                                 #i = 3
                                                                 #[1] = unique            eliminate
                                                                 #[1,2] = unique          eliminate
                                                                 #[1,2,3] = unique           shrink(left) - unique
                                                                 #[1,2,3,4] = unique          unique
j = 0                                                          
max_len = 0                                                    
                                                               
for i in range(len(arr)):                                                                                                     
    while arr[i] in seen:                                      
        seen.remove(arr[j])                                    
        j += 1                                                 
                                                               
    seen.add(arr[i])                                           
    max_len = max(max_len,  i - j + 1)                         
                                                               
print(max_len)                                                 
'''

#find the longest substring
#without repeating any character
#Example:
#input:"abcabcbb"
#output: --> abc
s = "abcabcbb"

seen = set()
left = 0
max_len = 0
longest = ""

for right in range(len(s)):
    while s[right] in seen:
        seen.remove(s[left])
        left += 1

    seen.add(s[right])

    if right - left + 1 > max_len:
        max_len = right - left + 1
        longest = s[left:right + 1]

print(longest)