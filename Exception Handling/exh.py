'''
Error: An error is a problem 
in the program causing 
abnormal termination

1.Syntax Error
2.Runtime Errors --> Exceptions
   --->occurs while executing the program

Example:
a = 10
b = 0
c = a/b  --> Zero Division Error

3.Logical Errors:
Program runs but gives wrong output
Example:

print(2*3+5) #11
print(2*(3+5)) #16

What is exeception handling ?
exception handling is a mechanism to handle 
run time errors gracefully without stopping
the program
Without exception:
1.Program crashes
2.Poor User experience
3.Data loss possible

with exception:
1.Program will execute normally
2.Proper error message 
3.Safer application

#Basic Exception:
Syntax:

"keywords: try,catch,finally,raise"

try:
    risky code
except:
    handling code


#lets write our first program
try:
    num = int(input("Enter a number:"))
    print(10/num)
except:
    print("Some error occured")

#Risky code will be inside try
#if exception occurs --> except execute


#above is not a good practice
#Hides actual problem
#difficult to debug
try:
    num = int(input("Enter a number:"))
    print(10/num)
except ZeroDivisionError:
    print("Cannot divide with 0")
#print(10/0)
except ValueError:
    print("Input should not be a string")


#common python exceptions:
#1.ZeroDivisionError ---> Division with 0
#2.ValueError --> Invalid Input
#3.TypeError --> Wrong datatype
#4.IndexError --> Invalid Index
#5.KeyError --> Invalid dictionary key
#6.FileNotFoundError --> File Missing
#7.Attribute Error --> Invalid Attribute
#8.NameError --> Variable is not defined

#Example:
try:
    lst = [10,20,30]
    index = int(input("Enter the index:"))
    print(lst[index])
except IndexError:
    print("Index out of range")
except ValueError:
    print("please enter integer")

#Else: if no Exception occurs
#syntax:
#try:
#    Code 
#except:
#    handling
#else:
#    success block


try:
    lst = [10,20,30]
    index = int(input("Enter the index:"))
    print(lst[index])

except IndexError:
    print("Index out of range")

except ValueError:
    print("please enter integer")

else:
    print("No exception occured")

#another example:
try:
    num = int(input("Enter the number:"))
    result = 100/num
except ZeroDivisionError:
    print("Zero")
else:
    print(result)
'''

#finally block executes always
#used for:
#1.closing files
#2.closing database connections
#3.cleanup activities
'''
try:
    Code 
except:
      handling
else:
    success block
finally:
     cleanup

try:
    file = open("data.txt")
except FileNotFoundError:
    print("File not found")
finally:
    print("Execution completed")

#ATM Machine
try:
    print("transaaction is processing")
except:
    print("transaction falied")
finally:
    print("Thanks for using ATM")

#import numpy as np
#import pandas as pd

try:
    a = 10/0
except ZeroDivisionError as e:
    print("error:",e)

#Nested try blocks
try:
    print("outer try")
    try:
        num = int(input("Enter number:"))
        print(10/num)
    except ZeroDivisionError as e:
        print("Error",e)
except:
    print("Outer Exception")

#raise : use to manually 
# generate exceptions

age = int(input("Enter the age:"))
if age <18:
    raise ValueError("Age should be 18 or greater")
print("Eligible")

#why custom exceptions;

class MyException(Exception):
    pass


#Bank Application

class InsufficientBalance(Exception):
    pass
balance = 5000
withdraw = int(input("Enter the amount:"))
if withdraw > balance :
    raise InsufficientBalance("Not enough balance")
print("withdraw successful")

#Task:write a custom exception
class Student(Exception):
    pass

def __init__(self,marks):
    self.marks = marks
    def calculate_result(self):
        try:
            average = sum((self.marks)/len(self.marks))
            print(average)
        except ZeroDivisionError as e:
            print("Error:",e)
    s1 = Student([100,200,300])
    s1.calculate_result(100)


#Login system:
class LoginSystem:
    def login(self,username,password):
        try:
            if username !="admin":
                raise ValueError("Invalid username")
            if password !="admin123":
                raise ValueError("Invalid password")
            print("Login successful")
        except ValueError as e:
            print("Error:",e)

#Generic Exceptions:
try:
    print(10/0)

except Exception as e:
    print(e)
'''

#Accept account balance 
# and withdrawl amount
#Raise Exception IF:
#1.withdrawl amount is -ve
#2.withdrawl amount exceeds balance
#3.withdrawl amount exceeds daily
#limit of 25000
#4.display remaining balance
#if transaction successful

#balance = float(input("Enter account balance:"))
#withdrawl_amount = float(input("Enter withdrawl amount:"))

try:
    balance = float(input("Enter account balance: "))
    withdrawal = float(input("Enter withdrawal amount: "))

    # Check for negative withdrawal
    if withdrawal < 0:
        raise Exception("Withdrawal amount cannot be negative")

    # Check for insufficient balance
    if withdrawal > balance:
        raise Exception("Insufficient balance")

    # Check daily withdrawal limit
    if withdrawal > 25000:
        raise Exception("Daily withdrawal limit exceeded")

    # Successful transaction
    balance = balance - withdrawal
    print("Transaction Successful")
    print("Remaining Balance:", balance)

except Exception as e:
    print("Error:", e)




























































































































































































































































































































































































































































































































































































































































































































































































































































































































































































    