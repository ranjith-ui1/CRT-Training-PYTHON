'''
count the frequency of the characters

Example:

input: aaabc
output:
a:3
b:1
c:1

dict = {'a':10,'b':3}

'''
'''
A = str(input("Enter the value: "))
target = input("Enter the target: ")
dict = {'a':3,'b':1,'c':1}
count = 0
for i in range(str):
    count = count + 1
print(i)
'''
'''
string = input("Enter the string: ")

freq = {}
for ch in string:
    if ch in freq:
        freq[ch] +=1
    else:
        freq[ch] = 1
for key in freq:
    print(freq[key])
'''
'''
Find the maximum freq character?

Example:
input: aaabcd
a:3
b:1
c:1
d:1


'''

string = input("Enter the Maximum string:")

freq = {}

for i in string:
    if i in freq:
        freq[i] +=1
    else:
        freq[i] = 1
max_freq = 0
max_char =""
for key in freq:
    if freq[key] > max_freq:
       #freq[a] > 0
       max_freq = freq[key]
       max_char = key
print(max_freq)