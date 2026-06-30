'''
what is function?
Function is ablock of reusable code.performs specific task

why functions?
1.Avoid repetition
2.Improves readability
3.Easy Debug
4.Modular programming


#function definition

def function_name(parameters):
    """Doc strings"""
    statements
    return value

    def --> keyword
    function_name -->identifiers
    parameters -->Input
    return -->Output

#Function calling:Executing the code

function_name()

fuctions are             two types
                           /    \
                Built In fun    User Defined functions

BuiltIn functions:which are already defined
Example: print()
input()
sum()
mean()
max()

UserDefined Functions:we will create our own logic
as per our requirment

'''

#Create a function
def hello():
    print("Hello World")

#call the funct
hello()

#Parameters:variable passed during 
# the function definition

def add(a,b): #a,d are parameters
    print(a+b)
#arguments = values  passed during function call
#calling the function
add(2,3)   #2,3 -- arguments
'''

Types of arguments:
1.Positional arguments:
arguments passed in order

Example:
def multiply(a,b):
    return a*b

#call the function 
multiply(2,3)    

#Task a fuction to calculate
simple interest using positonal args


'''
def   simple_interest(principal, rate, time):
    return (principal * rate * time) / 100


'''
3. Keyword arguments

def sub(a,b):
    return a -b

sub(b=5,a=10)    #No order
'''
#Task:call the simple interest funct
#using keyword arguments
def simple_interest(principal, rate, time):
    return (principal * rate * time) / 100

si = simple_interest(principal=1000, rate=5, time=2)
print(si)



def student(name,branch="CSE"):
    print(f"Student name is {name} and branch is {branch}")
#print("Rajesh")

student("Rajesh")
#output:Rajesh

#Task: create a function to calc 
# squares by default parameters

def squares(a=2): 
    return a*a
print(squares())
print(squares(9))

'''
#Variable length arguments

def total(*args):
    print(args)

#Call the function
total(10,20,30,40)

'''
#Variable length arguments

def total(*args):
    print(args)
    print(sum(args))

#Call the function
total(10,20,30,40)

#create a function to find sum of any numbers 
# of values
def any_numbers(*args):
    print(args)
    print(sum(args))

any_numbers(1,2,3,4,5)


'''
#Kwargs --> keyword arguments

def student_details(**kwargs)
     print(kwargs)

student_details(name="Rajesh",branch="CSE",RollNo="10")
'''
#Kwargs --> keyword arguments

def student_details(**kwargs):
     print(kwargs)

student_details(name="Rajesh",branch="CSE",RollNo="10")

#create a fuction to print employee details
#using kwargs

def employee_details(**kwargs):
    print(kwargs)

employee_details(name="Ranjith",salary="50,000")


#create a fuction to print employee details
#using kwargs
#Task:write args and kwargs together
def together(*args,**kwargs):
    print(args,**kwargs)

student_details(name="Rajesh",branch="CSE",RollNo="10")
employee_details(name="Ranjith",salary="50,000")
'''
return statement: send the value 
back to the caller

def add(a,b):
    return a+b
result = add(10,20)
print(result)
       print                |     return 
display the output              sends the value
cannot reuse                    can reuse

Multiple return values:

def calculate(a,b):
    return a+b,a-b,a/b

format: tuple

s,sub,div = calculate(20,30)


'''
def add(a,b):
    return a+b
result = add(10,20)
print(result)


def calculate(a,b):
    return a+b,a-b,a/b

#format: tuple

s,sub,div = calculate(20,30)
print(s,sub,div)

#Task:Create a function that returns
#1.min,2.max,3.avg of the numbers
def function(a,b,c):
    return a-b-c, a+b+c, a%b%c
min,max,avg = function(40,50,60)
print(min,max,avg)



#Doc 





def add(a,b):
    """This function adds two numbers
    and returns result"""
    return a+b
print(add.__doc__)
print(help(add))

#Task: write a docstring for 
# the simple interset program
def simple_interest(principal, rate, time):
    """This function find the simple interest
    and returns si"""
    return (principal * rate * time) / 100

si = simple_interest(principal=1000, rate=5, time=2)
print(si)
print(add.__doc__)
print(help(add))

'''
Variables scopes:

#1.Local scope
Variables declared inside the function

def test():
    x = 100
    print(x)
test()

#Global scope: outside the function
x = 100
def show():
   print(x)
show()

'''
def test():
    x = 100 # local variable

    print(x)
test()

x = 200  #global variable
def show():
   print(x)
show()


#accessing the local var outside the function

x =0
def update():
    global x
    x = x+5
update()
print(x)
'''
#Task: Try  without using global and tell me error
x = 0
def update():
    
    x = x+5
update()
print(x)
'''


'''
Task:
create a function bank_transaction()
which accepts:
1.account holder (string)
2.balance
3.transaction_type(deposit/withdraw)
4.amount

use:
default argumemts
return statement
global balance
print upadate balance
'''
balance = 1000
def bank_transaction(account_holder="Guest",transaction_type="deposit",amount=0):
    global balance
    if transaction_type.lower()=="deposit":
        balance += amount
    elif transaction_type.lower()=="withdraw":
        if amount <= balance:
            balance -= amount
        else:
            print("Invalid transaction_type")   
    else:
        print("Insufficient balance")
        return balance
    print(f"Account Holder: {account_holder}")
    print(f"Updated balance: {balance}")
    return balance
bank_transaction("Guest","despoit",amount=500)
bank_transaction("Guest","withdraw",amount=200)


'''
Lamba Function: is a small and anonymous function
#fuction without name
#defined using lambda
can pass any number of arguments
can have only one expression

Normal Function:

def add(a,b):
    return a+b

#write using lambda 

add = lambda  a,b:a+b

#calling the function
add(10,20)
#Task:Write a normal funct to square of num
convert the normal fun to lambda
'''
def squares(num): 
    return num*num

    print(squares (lambda a:a*a))

print(squares(8))
print(squares(9))

#single line
print((lambda x:x*x)(5))

#max number in 2
#c - programming
#ternary : ? :
#python:a if a > b else b
max_num=lambda a,b:a if a>b else b

#arr=list (map(int, input().split()))
#map():applies the function each element of iterable
#map(function,iterable)

#Example:
def square(x):
    return x*x

nums = [1,2,3,4]
result = list(map(square,nums))
print(result)

#write with lambda

nums = [1,2,3,4]
result = list(map(lambda x:x*x,nums))
print(result)

#Task:given a list of numbers
#Convert each number into cubes 
#  using map() and lambda
nums = [1,2,3,4,5]
result = list(map(lambda x:x**3,nums))
print(result)

'''
what is filter?
selects the elements based upon the condition

syntax:
filter(function,iterable)

'''
#Example:
'''
def is_even(x):
    return x%2==0

list = [1,2,3,4,5]
result = filter(is_even,list)
print(result)
'''
#lambda
nums = [1,2,3,4,5]
result = list(filter(lambda x:x%2==0,nums))
print(result)


#Task: Given with a list with frnds names
#filter the names letter starting with A

names = ["Anand","chetan"]
result = list(filter(lambda x:x.startswith("A"),names))
print(result)

'''
what is reduce()?
Repeatedly applies function
Reduces the iterable to single value
Syntax:
reduce(function,iterable)




'''
#functools --> Module
from functools import reduce

nums = [1,2,3,4,5]
result = reduce(lambda a,b:a+b,nums)
print(result)


def add(a,b):
    return a+b
nums = [1,2,3,4,5]
result = reduce(add,nums)
print(result)