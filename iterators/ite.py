'''
Iterators:
Gives one elememt at a time
on demand

python referes iterators:
memory efficiency
controlled access

Iterable:is an object can be looped
1.list
2.tuple
3.set
4.dict
5.string

Example:
nums = [10,20,30,40]

for x in nums:
    print(x)

    
syntax:
iterable_object = [1,2,3,4]
it = iter(iterable_object)
print(it)


iterable ----> iterator
'''
'''
iterable_object = [1,2,3,4]
it = iter(iterable_object)
print(it)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))
'''
'''
list 
 |
 iter()
 |
 Iterator
nums = [1,2,3,4]
 for x in nums:
     print(x)
it = iter(nums)
while True:
   try:
      x = next(it)     
    print(x)
   except stopIteration
      break
How loop in python works in internally
iterators --- will be used internal
iter(),next() 
'''

'''
x = [1,2,3,4]
for x in nums:
   print(x)
it = iter(nums)
while True:
    try:
      x = next(it)     
      print(x)
    except stopIteration:
    break
'''



'''
nums = [2,3,4]
it = iter(nums)

name ="python"

it = iter(name)
print(next(it))

t = (1,2,3)
it = iter(t)
print(it)


d = {"a":10,"b":20}

it = iter(d)
print(next(it))
'''
'''
#Iterator No:
nums = [i for i in range(100000)]
#huge memory

#iterator approach
nums = iter(range(100000))
#only the current element
#will be processed
'''
'''
#Creating a custom iterator
#count

class Count:
    #constructor
    def __init__it(self,limit):
        self.num = 1
        self.limit = limit
        return self
    def __iter__(self):
        return self
    def __next__(self):
        if self.num > self.limit:
            raise StopIteration
        x = self.num
        self.num +=1
        return x
#object creation    
c = Count(5)

#print(next(c))
#print(next(c))

for i in c:
    print(i)
'''
'''
#Create a custom iterator
#for even numbers
'''
class EvenNumbers:
    #constructor
    def __init__(self,limit):
        self.num = 2
        #max limit
        self.limit = limit
#This method makes the object iterable
#it returns the iterator object itself
    def __iter__(self):
        return self
    def __next__(self):
        if self.num > self.limit:
            raise StopIteration
        x = self.num
        self.num +=2
        return x
e = EvenNumbers(10)      

for i in e:
    print(i)

