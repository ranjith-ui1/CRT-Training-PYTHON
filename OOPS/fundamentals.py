'''
OOPS: Object Oriented Programming (paradigm)

programs are organized using objects
objects contains :
1.data (variables)
2.behaviour(functions/methods)

OOP notnonly focuses on functions
but also real world entities

car --> object
student --> object

Each object have here:
will have properties and actions
             |              |
        variables         Methods
Earlier the programming was written OOPs

1.difficult to manage the large level projects
2.code duplication
3.less security
4.difficult maintenance

OOPS solve the above problems:
1.Classes
2.Objects
3.Encapsulation
4.Inheritance
5.abstraction
6.polymorphism

'''
'''
#procedural programming
name = "Ramya"
marks = 30
def display():
    print(name,marks)

display()

#OOP approach:

class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    def display(self):
        print(self.name,self.marks)
#object
s1 = Student("MANISH",100)
s1.display()
#data + functions ---> 
'''
'''
advantages:
1.code reusability
2.Better organization - modular and structure
3.Security --> Encapsulation
4.Easy maintenance: update,debug
5.real world modelling
6.scalability: large applications
'''

'''
class : Blueprint of an object
collection of var,methods ??

Blueprint:
can be used to build many houses
'''

'''
class ClassName:
    pass

'''
'''
class : keyword creates class 
classname : identifiers
pass : empty block'''
'''


#Object:Instance of a class
           #or
#actual memory representation of a class           
class Student:
    pass

#Create an object
obj = Student()
print(obj)


obj --> instance name (object)
Student --> class name
'''

'''
class Car:
    brand = "Audi" 
    #Method
    #self:Refers to current object
    def start(self):
        print("Car started")

#create the objects
#both objects has different memory location
c1 = Car()
c2=Car()
c1.start()
c2.start()
print(c1.brand)
c1.brand #class --> obj searches 
#for brand inside the class


#Task:Create a class named as employee
#Create two var company name and name_emp
#create two methods to access name and comp_name
#create two objects and access var and method
'''
'''
class Employee():
    name = "Ranjith"
    companyname = "Google"
    def display(self):
        print("Hello",self.name)
    def start(self):
        print("Hello",self.companyname)
#create two methods
e1 = Employee()
e2 = Employee()
print(e1.name)                                          #print(e1)
print(e1.companyname)                                   #print(e1)
print(e2.name)
print(e2.companyname)
'''

'''
Constructer : __init__()
special method
automatically called when object is created

used : initializing the object data

'''

''''
class Student:

    def __init__(self):     #constructer
        print("Constructor is called")
s1 = Student()                 #object creation

'''

'''
Student()
|
object created
|
__init__automatically called
|
automatically
|
automatically initializing

if no constructor
'''

'''
class Student:
    pass
s1 = Student()
s2 = Student()
s1.name = "Ranjith"
s2.branch = "CSE"

#Example with constructor
class Student:

    def __init__(self):
        self.name = "Ranjith"
        self.age = 22
obj1 = Student()

print(obj1.name)
print(obj1.age)
'''

'''
self --> current object (obj1)
self -->obj1

#Constructor with parameters
'''
'''
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
obj2 = Student("Ranjith",22)
obj2.name
obj2.age
print(obj2.name)
print(obj2.age)
'''

'''
self --> obj2
name : "Ranjith"
age : 22

obj2_______________
name = "Ranjith"
age = 22



Step by Step
1.Object memory allocated
2.__init__ is called automatically
3.Self points to objects
4.Variables initialized
5.Object returned
'''

'''
#default Constructor
class Test:
    def __init__(self):
        print("Default Constructor")

t = Test()
#parametrized constructor
class Test:
    def __init__(self,x):
        self.x =100
        print(x)
t = Test()
'''


'''
constuctor                |     Normal method
Automatically called         Manually call it
Name fixed:__init__          Any name
used for initialization      used for operations
Executes during object       Executes  when called object
creation

class Student:
    def __init__(self):
        print("Constuctor")
    #Normal method
    def display(self):
        print("Normal method")
c1 = Student()
c1.display()
'''


'''
Instance Variables:
variables that belong to an object
separate copy created for every object

They store:
   object-specific data

Student   |    Name     | Marks
s1        |   Manish    |   98
s2        |   Rajesh    |   99
Each object stores its own data

class Student:
    def __init__(self,name,marks):
        #instamce variables
        self.name = name
        self.marks = marks
s1 = Student("Manish",98)
s2 = Student("Rajesh",99)
print(s1.marks)
print(s2.marks)
  |
  |
  |

s1 object 
----------
name = "Manish"
marks = 98

s2 object
----------
name = "Rajesh"
marks = 99

Objects do not share instance variables


#Instance methods
class Student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    #instance method
    def display(self):
        print(self.name)
        print(self.marks)
s1 = Student("Rajesh",98)
s1.display()


#Dynamic object properties
#adding the variables dynamically
#after creating object

class Student:
    pass
s1 = Student()
s1.name = "Manish"
s1.age = 28
print(s1.name)

class Student:
    #class variable
    college_name = "CITY"
    def __init__(self,Branch):
        #Instance variable
        self.Branch = Branch
    #wont creates object data
     #Normal method    
    def display(self):
        print(self.college_name)
s1 = Student("CSE")
s2 = Student("CSD")
print(s1.college_name)
print(s2.college_name)


#Self : refers to current object
                #or
#reference variable pointing to current object
class Student:
   def display(self):
      print("hello")
s1 = Student()
s1.display()

s1.display()
|
Student.display(s1)
|
self-s1(self points to s1)

class Student:
    def show(self):
        print(self)  
s1 = Student()
s2 = Student()
print(s1)
print(s2)
s1.show()
s2.show()

class Employee:
    company = "Google"
    def display(self):
        print(self.company)
e = Employee()
#Two ways access:
print(e.company)
#No object use
print(Employee.company)

#class methods:
#work with class variables
#operate on class level data

#@classmethod - decorator
#Basic example for class method
class Student:
    college = "CITY"
    @classmethod
    def show_college(cls):
        print(cls.college)


Student.show_college()


#@classmethod:
#decorator which tells python:
#This method belongs to class not object

#self --> current object
#cls  ---> current class

#Task:create a class named as employee
#create one class var
#use @classmethod to apply
#on method company_name
#print the company name
#using multiple objects

class Employee:
    company_name = "facebook"
    @classmethod
    def change_company(cls,new_name):
        cls.company_name = new_name
        

Employee.change_company("Google")
print(Employee.company_name)
#Employee.show_company()
#objects

e1 = Employee()
print(e1.change_company)
e2 = Employee()
print(e2.change_company)


#diff btw instance method and class method

#instance method          |    class method
#works oh the object data |  works on class data
#uses self                |  cls - current class
#need object              |  directly using class
#Access the instance var  |  Acess class Variables

class Student:
    college = "CITY"

    #instance method : refers object
    def  instance_method(cls):
        print("Instance method")
        #class method : refers class
    @classmethod
    def class_method(cls):
       print("Class Method")

#static method:
#does not uses:object,class

#they are:
#utility/hepler methods

#self,cls -->

#Example:
#add()
#multiply()

#@staticmethod --> decorator
#static method
class calculator:
    @staticmethod 
    def add(a,b):
        return a+b
print(calculator.add(10,20))

#independent method
#logically belongs to class but
#no dat required from class
class Message:
    @staticmethod
    def greet():
        print("hello students")
print(Message.greet())
'''
#Task: Create a class named as Student
#create constructor
#class variable
#instance variables
#instance method
#class method
#static method

class Student:
    #class variable
    college = "CITY"
    #create constructor
    def __init__(self,name,marks):
        #instance variables
        self.name = name
        self.marks = marks

    def display(self):
        #instance method
        print(self.name)
        print(self.marks)
 
    #classmethod
    @classmethod
    def class_method(self,name,marks):
       print("college")

    #staticmethod
    @staticmethod
    def greet(self,name,marks):
        print("name,marks")

print(Student.greet())
#s1 = Student()
