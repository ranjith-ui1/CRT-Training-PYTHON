'''
n = int(input())

for i in range(n):
    for j in range(i):
        if i == 1 or i == 3:
         print("0",end="")
         print("",end="")
    else: 
         print("1",end="")
         print("",end="")
    for k in range(i-1-0):
        if i == 2 or i == 4:
            print("01",end="")
    print()
'''

n = int(input())

for i in range(1,6):                                    #11111111
    for j in range(i):
        print((i+j) %2,end="")
    print()


n = int(input())

for i in range(n):
    for j in range(n):
        if i == j or i + j == n - 1:
            print("*",end="")
        else:
            print("-",end="")
    print()

n = int(input())
for i in range(1,n+1):
    if i % 2 != 0:
        for j in range(1,i+1):
            print(j,end="")
    else:
        for j in range(i,0,-1):
            print(j,end="")
    print()

n = int(input())

for i in range(n,0,-1):
    for j in range(i):
        print(chr(65+j),end="")
    print()
for i in range(2,n+1):
    for j in range(i):
        print(chr(65+j),end="")
    print()



n = int(input())

for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print("*",end="")
        else:
            layer = min(i,j,n - 1 - i,n - 1 - j)
            print(layer,end="")
    print()


s = input()

result = ""

for i in range(len(s)):
    if i % 2 == 0:
        result += s[i].upper()
    else:
        result += s[i].lower()
print(result)

s = input()

freq = {}

for ch in s:
    freq[ch] = freq.get(ch,0)+1
max_freq = max(freq.values())
answer = min(ch for ch in freq if freq[ch] == max_freq)
print(answer)

s = input()

original = "" 

for i in range(0,len(s),2):
    original += s[i]
print(original)

s = input()
k = int(input())

result = ""

for ch in s:
    new_char = chr((ord(ch)-ord('a')+ k % 26 + ord('a')))
    result += new_char
print(result)

s = input()

max_score = 0

for i in range(1,len(s)):
    left = set(s[:i])
    right = set(s[:i])

    score = len(left & right)

    max_score = max(max_score,score)
print(max_score)