'''
what is a set?

collection of  unordered unique element
->unordered
->unique (Never allows duplicates)
why?
->fast searching --> O(1)
->duplicates removal

how to create a set?

numbers = {1,2,3,4,5}
print(numbers)



'''

#Creation of set
numbers = {1,2,3,4,5}
print(numbers)

numbers = {1,2,2,2,3,4,5}
print(numbers)

num = [1,2,3,3,4,4,5]

unique = set(num)

print(unique)
#checking the mutability

#numbers[0] = 10

#print(numbers)

#set is unordered ---> fixed indexing (No)

numbers.add(10)

#1st way -->create
num = {1,2,3,4,5}

#2nd way -->create
s = set([1,2,3,4,5])

#freq = {}

#empty set - creation
s = set()

s.add(1)
print(s)

#Multiple elements:
s.update([2,3,4,5])
print(s)

#Removing the element
#s.remove()
print(s)

#discard:
print(s.discard(10))                                                    #safe removal
print(s)

#pop():Delets the random element
s.pop()
print(s)

#clear():
print(20 in s)

'''
what is hashing?
Hashing will convert data into the
unique hash values

Python uses:
1.hash tables
2.Hash functions
target = 10
set = {1,2,3,4,10}

unlike linear search
hash(10)
it directly jumps to target or location

search,insert,delete --> O(1)

Set Operations:

1.Union      |
2.Intersection
3.Difference

'''
a = {1,2,3,4}
b = {5,6,7,8}

print(a|b)
print(a.union(b))

#intersection

print(a & b)
print(a.intersection(b))

#Difference

print(a - b)
print(a.difference(b))

#symmetric difference:
a = {1,2,3}
b = {2,3,4}

print(a^b)
a.symmetric_difference(b)

#sub and superset

a = {1,2}
b = {1,2,3,4}

print(a.issubset(b))
print(b.issuperset(a))

#frozenset: Immutable version of set
#cannot add
#cannot del
#cannot update
fs = frozenset([1,2,3,4,5,])

print(fs)

'''
feature           List  tuple  dictionary  set
ordered            yes   yes     No        No
Mutability         yes   No     yes        yes
Allow duplicate    yes   yes   keys:no   val:allow No
Indexing            yes  yes    No         No


can I store list inside the set?
1.list
2.dict
3.set

Task:
create a list with squares of numbers
convert the list with
squares of a number to set
Try to repeat  the squares two times
add the multiples of 2 to the same set at a single time
-->separate the set with 2 diff sets
multiples of 2
squares
Now perform all the set operations on both
'''
# Squares of numbers
squares = {1**2, 2**2, 3**2, 4**2, 5**2}

# Repeating squares (duplicates are ignored in sets)
squares.update([1, 4, 9, 16, 25])

# Multiples of 2
multiples = {2, 4, 6, 8, 10}

print("Squares:", squares)
print("Multiples of 2:", multiples)

# Set operations
print("Union:", squares | multiples)
print("Intersection:", squares & multiples)
print("Difference (Squares - Multiples):", squares - multiples)
print("Difference (Multiples - Squares):", multiples - squares)
print("Symmetric Difference:", squares ^ multiples)

#problem:2
#find the  length of longest  consective sequence
#input:[100,4,200,1,3,2]
#output:[4] 1,2,3,4

nums = [100, 4, 200, 1, 3, 2]

s = set(nums)
longest = 0

for num in s:
    if num - 1 not in s:  # Start of a sequence
        length = 1
        while num + length in s:
            length += 1
        longest = max(longest, length)
print([longest]) 
'''
Example Sets
Squares = {1, 4, 9, 16, 25, 36, 49, 64, 81, 100}
Multiples of 2 = {2, 4, 6, 8, 10, 12, 14, 16, 18, 20}
Results
Union = {1, 2, 4, 6, 8, 9, 10, 12, 14, 16, 18, 20, 25, 36, 49, 64, 81, 100}
Intersection = {4, 16}
Squares  Multiples = {1, 9, 25, 36, 49, 64, 81, 100}
Multiples  Squares = {2, 6, 8, 10, 12, 14, 18, 20}
Symmetric Difference = elements that belong to exactly one of the sets.
'''