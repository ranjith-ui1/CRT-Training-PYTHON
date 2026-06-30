'''
what is a list?

list: collection of ordered elements

                                        Mutability
                                          /    \
                                        Mutable Immutable
                                         |          |
                                        can modify  cant modify

List is mutable:
Allow's duplicate ----> yes list allows duplicate
#dynamic in size.         

#Syntax:

list_name = [elements]
stores heterogeuos element
'''
'''
numbers = [10,20,30,40]

print(type(numbers))

data = [10,10.4,"python",True]
print(type(data))

#accessing the elements

a =[10,20,30,40]
   # 0  1  2  3
print(a[0])
print(a[2])

#check the mutability

a[0] = 60

print(a)

#negative indexing

a =[10,20,30,40]
   # -4 -3 -2 -1
print(a[-1])
print(a[-2])

#Slicing:

#list[start:end:step]

a[0:3]
print(a[0:3])
print(a[:3])
print(a[::2])    #skip "::" used

#List methods

#append:
b = [10,20]
b.append(30)
print(b)

#extend:extend the multiple elements
b = [10,20]
b.extend([40,50,60])
print(b)

#append ---> insert 

b = [10,20]
b.insert(2,30)          # index- 2,      object-30
print(b)

#remove-->removes the element

b = [10,20]
b.remove(20)
print(b)


#pop -->
b = [10,20,30]
b.pop(0)
print(b)

#clear() ---> delets all elements 

b.clear()
print(b)

#index() ---> retuns the position
b = [10,20,30]
b.index(30)
print(b.index(30))

#count():counts the occurances of the element
b = [10,20,30]
b.count(20)
print(b.count(20))

#reverse():
b = [10,20,30]
b.reverse()
print(b)

#copy():creates the copy

c = b.copy()
print(c)

#sorting in list:

a = [5,0,2,4,3,1]

#sort() ----> sorts inascending order
a.sort()

print(a)
#print(a.sort())

#Descending order:

a.sort(reverse=True)
print(a)

#sort vs sorted:creates a new list

b = sorted(a)
print(b)
'''
'''
Task: create a list with 5 best frnds
1.add a new frnd just introduced
2.Remove the 2 frnds just have had a fight
3.add 3 close frnds at a single time
4.sort the frnds in alphabetical order
5.delete the frnd at index 5
6.copy the frnds list in a new list
7.then perform clear on previous list

'''
'''
frnds = ["dinesh","narendra","anand","simha","chetan"]

frnds.append("bharath")
print(frnds)

frnds.remove("dinesh")
frnds.remove("narendra")
print(frnds)

frnds.extend(["venkata","asif","ranjith"])
print(frnds)

frnds.sort()
print(frnds)

frnds.remove("simha")
print(frnds)

frnd = frnds.copy()
print(frnd)

frnds.clear()
print(frnds)
'''
#nested list?
a = [[1,2,3],[4,5,6]]
print(a[0][0])
print(a[1][1])

#iteration over the list

a = [10,20,30,40]
for i in a:
     print(a)

#range
for i in range(len(a)):
     print(a[i])

#List comprehension:

# [expression for variable in iterable]

#Example:
squares = [x*x for x in range(1,6)]

print(squares)
'''
Tuple: collection of ordered elements
immutable:
Tuple:more faster then list
allow duplicates

t = (1,2,3)

features list tuple
Mutable             yes no
duplicates          yes yes
ordered             yes  yes
performance         slow fast
Syntax                []  ()

#indexing:
t = (1,2,3,4)
     0,1,2,3
t[0]
'''
t = (1,2,3,3.12)

print(t)

print(t[0])

#check mutability

#t[0] = 9

#Tuple pack and unpack
#a,b,c = (10,20,30)

#packing

t = (10,20,30)

#unpacking

a,b,c = t
print(a)
print(b)
print(c)

#tuple methods

t.count(10)
print(t.count(10))

t.index(10)
print(t.index(20))

'''
why use tuple?  ----> fixed data
list: dynamic data 

can tuple consist of list ?

what is difference between append and extend

append: individual elements
extend: multiple elements

#difference between list and tuple
#sort vs sorted

a = [1,2,3]
a.append([4,5,6])
print(a)
'''
'''
t = ([1,2,3],10,3.14)

t[0].append(20)
print(t)

a = [1,2,3]
a.append([4,5,6])
print(a)

a = [(1,2,3)]
print(a)
'''

#problem -8:
#Find the largest odd number:

#Example:
#input:[1,2,4,6,9]
#output:9

