'''
n = int(input())
arr = list(map(int, input().split()))
even_sum = 0
odd_sum = 0
for i in range(n):
    if i % 2 == 0:       #if i add even indexes
        even_sum += arr[i]
    
    else:
        odd_sum += arr[i]
    
print(even_sum, odd_sum)
'''
'''
n = int(input())

tup = tuple(map(int, input().split()))

product = tup[0] * tup[3]

print(product)
'''
'''
n = int(input())
arr = list(map(int, input().split()))
k = int(input())

count = 0
for num in arr:
    if num < k:
        count += 1
print(count)
'''
