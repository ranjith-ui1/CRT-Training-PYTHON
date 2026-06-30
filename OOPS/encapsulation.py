'''
what is encapsulation?
binding data and methods together into a single unit

And:
restricting direct access to data 

Encapsulation protects the data from
1. unauthorized access
2. accidental modifications

similarly in oops:
data is hidden inside the class accessed using methods

key-idea:
data+methods
   |
combined into a single unit 
      |
controlled access 

Features of encapsulation:
1.security
2.data hiding
3.controlled access
4.Better maintenance
5.Better organization

'''
#no encapsulation
# balance=50000
# balance=-50000

#encaplsulation
# class Bank:
#     def _init_(self):
#         self.balance=10000

#     def deposite(self,amount):
#         self.balance+=amount

#     def show_balance(self):
#         print(self.balance)

# b1=Bank()
# b1.deposite(5000)
# b1.show_balance()  #data and methods are bound together
    
#data hiding
#restricting access to direct variables
'''

goal:prevent data modifications
misuse of data

access mofifiers in python:
1.public:default
2.protected:single underscore
3.private:__double_underscore



'''
#1.:public:members can be accessible every where
#default access type in python

# class Student:
#     def _init_(self):
#         self.name="megha"

# s1=Student()
# print(s1.name)

'''
accessed anywhere
no restriction
default behaviour
'''

#protected:_single_underscore
#should no be accessed directly outside the class

# class Student:
#     def _init_(self):
#         self._marks=90
# s1=Student()
# print(s1._marks)
'''
python protected members are not exactly protected

_marks:protected by convention

please dont access it directly

where to use?
1.during inheritance
2.for internal usage

'''
'''
Private:__underscore

used for :strong data hiding
'''
# class Student:
#     def _init_(self):
#         self.__marks=90

# s1=Student()
# print(s1.__marks)  #cant access out of the class 

#reason:Name Mangling:
# __marks
#    |
# Student_marks
'''
prevent:
accidental direct access
acciddental overriding

'''
#can i access private var inside the class ? yes u can
# class Student:
#     def _init_(self):
#         self.__marks=90
#     def show(self):
#         print(self.__marks)
# s1=Student()
# s1.show()# accessed within the same class

#try to access using name mangling
# class Student:
#     def _init_(self):
#         self.__marks=90
# s1=Student()
# #i am using name mangling to access
# print(s1.Student_marks)

'''
self.__marks
     |
python will convert
      |
self.student_marks

'''
'''
Access modifiers           | syntax        | accessible outside
1.Public                     variable           yes
2.protected                  _variable        yes(convention only)
3.private                   __variable        no (directly)

#Task:create a class named "BankAccount"
#balance-->private
#deposite
#withdraw amount
#check for balance
#print balance using name mangling
'''
# class BankAccount:
#     def _init_(self):
#         #private variable
#         self.__balance=50000
#     def deposite(self,amount):
#         self.__balance+=amount
       
#     def withdraw(self,amount):
#         if amount<=self.__balance:
#             self.__balance-=amount
#         else:
#             print("insufficient amount")
#     def show_balance(self):
      
#         print(self.__balance)
# b=BankAccount()
# b.deposite(500)
# b.withdraw(200)
# b.show_balance()
# print(b.BankAccount_balance)

'''
Getters and setters:
getters-->read the data
setters-->modify/update the data

#why use?
student.marks=-90
no validation

'''
#without getters and setters
# class Student:
#     def _init_(self):
#         self.marks=90        
# s1=Student()
# s1.marks=-50  #accepted
# print(s1.marks)

# #using getters and setters
# class Student:
#     def _init_(self):
#         self.__marks=90
#     #getter method
   
#     def get_marks(self):
#         return self.__marks
#     #setter method
    
#     def set_marks(self,value):
#        if value>=0:
#           self.__marks=value
#        else:
#            print("invalid marks")

# b1=Student()
# print(b1.get_marks())
# b1.set_marks(95)
# print(b1.get_marks())
# b1.set_marks(-95)
# print(b1.get_marks())
#task :create a class BankAccount
#create getter for returning balance
#create setter for updating balance
#amount>=0

# class BankAccount:
#     def _init_(self):
#         self.balance=0
#     def get_balance(self):
#         return self.balance
#     def deposite(self,amount):
#         self.balance+=amount
#     def set_withdraw(self,amount):
#         if amount<=self.balance:
#             self.balance-=amount
#         else:
#             print("insufficient amount")
# balance=int(input())
# deposite_amount=int(input())
# withdraw_amount=int(input())
# b1=BankAccount()
# b1.deposite(balance)
# b1.deposite(deposite_amount)
# b1.set_withdraw(withdraw_amount)
# print(b1.get_balance())   

    
'''
obj.setmarks
obj.getmarks


'''
# class Student:
#     def _init_(self):
#         self.__marks=90
#     #getters
#     @property
#     def marks(self):
#         return self.__marks
#     @marks.setter
#     def marks(self,value):
#         if value>=0:
#             self.__marks=value
#         else:
#             print("invalid marks")
# s1=Student()
# print(s1.marks)
# s1.marks=-50
# print(s1.marks)
'''
problem-1:
Student marks validator
create a class named student :
requirements:
private variables-->__marks
methods set_marks(marks)
method get_marks()

rules:
Marks must be btw 0-100
otherwise print 
invalid marks

example:input[85]-->85
              -104-->invalid marks
              205-->invalid marks
'''
# class Student:
#     def _init_(self):
#         self.__marks=90
#     #getters
#     @property
#     def marks(self):
#         return self.__marks
#     @marks.setter
#     def marks(self,marks):
#         if 0<=marks<=100:
#             self.__marks=marks
#         else:
#             print("invalid marks")
# marks=int(input())
# s1=Student()
# s1.marks=marks
# print(s1.marks)


# class Student:
#     def _init_(self):
#         self.__marks=0
#     #getters

#     def get_marks(self):
#         return self.__marks
    
#     def set_marks(self,marks):
#         if 0<=marks<=100:
#             self.__marks=marks
#         else:
#             print("invalid marks")
# marks=int(input())
# s1=Student()
# s1.set_marks(marks)
# if 0<=marks<=100:
#     print(s1.get_marks())
'''
Employee salary manager
creat a class named as Employee
requirements:
1.private var- __salary
2.salary should not be <15000
3.method increase_salary(percent)
if invalid:invalid salary

input:20000
perccent=10
output=22000


'''
# class Employee:
#     def _init_(self):
#         #private var
#         self.__salary=0
#     def set_salary(self,salary):
#         if salary>=15000:
#             self.__salary=salary
#         else:
#             print("invalid salary")
   
#     def increase_salary(self,percent):
#         self._salary+=(self._salary*percent/100)
#     def get_salary(self):
#         return self.__salary

# salary=int(input())
# percent=int(input())
# e=Employee()
# e.set_salary(salary)
# if salary>=15000:
#     e.increase_salary(percent)
#     print(e.get_salary())

'''
password manager
create a class PasswordManager:
rules:
1.minimum 8 characters
2.one uppercase
3.one lowercase
4.one digit

if invalid
weak password
else:
password set successfully

example:
input:"Megha123"
output:password set successfully

'''
# class PasswordManager:
#     upper=False
#     lower=False
#     digit=False
#     def _init_(self):
#         self.__password=""
#     def set_password(self,password):
#         if len(password)<8:
#             print("weak Password")   
#             return
#         for ch in password:
#             if ch.isupper():
#                 upper=True
#             elif ch.islower():
#                 lower=True
#             elif ch.isdigit():
#                 digit=True
#         if upper and lower and digit:
#             self.__password=password
#             print("password set successfully")
#         else:
#             print("weak password")
#     def get_password(self):
#         return self.__password
# password=input()
# p=PasswordManager()
# p.set_password(password)
#print(p.get_password())
'''
problem-4:
E-commerce shopping cart
create a class shopping cart
features:
1.private var-__total
2.add items
3.remove the items
4.apply discount

rules:
1.total should never become zero
2.discount only if total>1000
methods:
1.add_item(price)
2.remove_item(price)
3.apply_discount(percent)
4.get_total()

'''
# class ShoppingCart:
#     def _init_(self):
#         self.__total=0
#     def add_items(self,price):
#         if price>0:
#            self.__total+=price
#     def remove_item(self,price):
#         if price<=self.__total:
#            self.__total-=price
#     def set_apply_discount(self,percent):
#         if self.__total>=1000:
#             self._total-=(self._total*percent/100)
#     def get_total(self):
#         return self.__total
# n=int(input())

# s=ShoppingCart()
# for _ in range(n):
#     price=float(input())
#     s.add_items(price)
# remove_price=float(input())
# s.remove_item(remove_price)
# percent=float(input())
# s.set_apply_discount(percent)    
# print(s.get_total())