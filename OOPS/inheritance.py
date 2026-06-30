'''
What is inheritance?
a mechanism where one clas acquires the 
properties and methods of anther class
                or 
one class reuses the features of another class

Simple understanding.
a child class can
use variables
use methods
of parent class without
rewriting the code

Example:
vehicles:
car,bike,bus

All  vehicles have 
start(),stop()
No need to repeated code

write code once
|
use num of times

Advantages or why ?
1.Code Reusability
2.Reducing the code duplication
3.Better organization
4.Easy Maintenance

Terms:
Parent: Base or super class
child: sub class/dervied

            parent
              |
            child

Syntax:
class Parent:
    pass

class Child(Parent):
    pass    

#Basic Example:
class Animal:
    def eat(self):
        print("Animal is eating")
#child class
class Dog(Animal):
    pass
#have to create object 
# for child class
d1 = Dog()
d1.eat()


Dog class does not contains eat()
               |
Python searches in animal class
               |
    Method is found and executed

#No Inheritance

class Dog:
    def eat(self):
        print("eating")
class Cat():
    def eat(self):
        print("eating")


#with inheritance
class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    pass
class Cat(Animal):
    pass
c1 = Cat()
c1.eat()
d1 = Dog()
d1.eat()

#accessing the parent variables
class Person:
    def __init__(self):
        self.name = "Glory"
class Student(Person):
    pass 

s1 = Student()
print(s1.name)

#Types of Inheritance in python
#1.Single Inheritance
#2.Multipe Inheritance
#3.Multilevel Inheritance
#Hierarchical Inheritance
#5.Hybrid Inheritance

1.Single Inheritance:
One child class inherits from one parents class

              Parent
                |
              Child

#Example:
class Animal:
    def eat(self):
        print("eating")
class Dog(Animal):
    def bark(self):
        print("Barking")
d1 = Dog()                                                  #obj = class()  --> obj.method()
d1.eat()                                                    #obj = class  --> obj.method
d1.bark()

2.Multiple Inheritance:
one child class inherits from multiple parents

          Parents 1     Parents 2
               \        /
                  Child


#Example:
class Father:
    def money(self):
        print("Father's Money")
    
class Mother:
    def gold(self):
        print("Mother's Gold")
class Child(Father,Mother):
    pass
c1 = Child()
c1.money()
c1.gold()

3.Multilevel Inheritance:
Inheritance chain of multiple levels

            Grandparent
                |
              Parent
                |
              Child

#Example:
class Grandparent():
    def house(self):
        print("Grand parents House")
class Parent(Grandparent):
    def car(self):
        print("Parents Car")
class Child(Parent):
    def bike(self):
        print("Child's Bike")
c1 = Child()
c1.house()
c1.car() 
c1.bike()

#4.Hierarchical Inheritance 
Multiple child classes inherit from one parent

                 Parent
                 /   \
            Child1    Child2


#Example:
class Animal:
    def eat(self):
        print("Eating")
class Dog(Animal):
    def bark(self):
        print("Barking")
class Cat(Animal):
    def meow(self):
        print("Meow")
c1 = Cat()
c1.eat()

#5.Hybrid Inheritance:
two or more inheritance types:
1.hierarical and multiple
            A
         /    \
        B      C
        \     /
           D

#Example
class A:
    def show_a(self):
        print("class A")
class B(A):
    def show_b(self):
        print("class B")
class C(A):
    def show_c(self):
        print("class C")

class D(B,C):
    def show_d(self):
        print("class D")
d1 = D()                                        #obj = class()
d1.show_a()                                     #obj.method()
d1.show_b()                                     #obj.method()
d1.show_c()                                     #obj.method()
d1.show_d()                                     #obj.method()

#Example: check the inheritance
class Animal:
    pass 
class Dog(Animal):
    pass
c1 = Dog()
print(isinstance(c1,Animal))
print(issubclass(Dog,Animal))


class Parent:
    def __init__(self):
        print("Constructor called")
class Child(Parent):
    pass

c1 = Child()

1.Methods
2.Varibles
3.Constuctor

#Example:
#Problem:1
#Create a parent class Animal
#With method sound()

#that should print
#Animal Makes sound

#Create a child class Dog()
#that inherits the animal


#create object of Dog and call
#inherited sound()

class Animal:
    def sound(self):
        print("Animal Makes sound")
class Dog(Animal):
    pass
d1 = Dog()
d1.sound()

#problem:2
#student and college create a parent class college
#Class var --> college_name
#Create a child class student with
#instance var --> student_name

class College:
    college_name = "CITY"
class Student(College):
    def __init__(self,student_name):
        self.student_name = student_name

    def display(self):
       print(self.college_name)
       print(self.student_name)

s1 = Student("Rajesh")
s1.display()


problem :3
#create:
Vehicle class, with method start(), 
Create another class car, class inheriting Vehicle.
Create another class Sportscar, class inhertiting the class
add Method:
speed()

inside the spports Car:
call:
start()
speed() using sportscar object

class vehicle:
    def start(self):
        print("Vehicle Started")
class Car(vehicle):
    pass
class Sportscar(Car):
    def speed(self):
        print("speed")
sp = Sportscar()
sp.start()
sp.speed()


Problem:4
Employee skill system
Create:
class Programmer with method coding()
class Designer with method designing()

Create a child class Employee inheriting
both classes
call both methods using Employee objects

#Example
class Programmer:
    def Coding(self):
        print("Writes code")
class Designer:
    def designing(self):
        print("Is a Best Designer")
class Employee(Programmer,Designer):
    pass
e1 = Employee()
e1.Coding()
e1.designing()




#problem:5
Employee Bonus Mgmt
A company wants to calc yearly bonuses for different types of employees
create a base class Employee:
with:
name,salary
create method:
calculate bonus()

then create two child classes

developer
Bonus = 20% of salary

manager
Bonus = 35% of salary

Write a program to:
1.Take employee details as input
2.create objects based on employee type
3.Display:
employee name
role
Bonus amount

Input format:
role,name,salary

output format:
Name:<name>
Role:<role>
Bonus:<bonus>

Sample:
3
Developer Rahul  50000
Manager   sneha  80000
Developer Arjun  60000

output:
Name:Rahul
Role:Developer
Bonus:10000.00

class Employee:
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary

    def calculate_bonus(self):
        return 0


class Developer(Employee):
    def calculate_bonus(self):
        return self.salary * 0.20


class Manager(Employee):
    def calculate_bonus(self):
        return self.salary *0.35


n = int(input())
1st way
employees = []

for _ in range(n):
    role, name, salary = input().split()
    
    if role.lower() == "developer":
        emp = Developer(name, salary)
    elif role.lower() == "manager":
        emp = Manager(name, salary)
    else:
        emp = Employee(name, salary)
    
    employees.append((emp, role))

# Display output
for emp, role in employees:
    bonus = emp.calculate_bonus()
    print(f"Name:{emp.name}")
    print(f"Role:{role}")
    print(f"Bonus:{bonus:.2f}")
'''

'''
2nd way
def display(n):
    if n == 0:
        return

    role, name, salary = input().split()
    salary = float(salary)

    emp = Developer(name, salary) if role == "Developer" else Manager(name, salary)

    print(f"Name:{name}")
    print(f"Role:{role}")
    print(f"Bonus:{emp.calculate_bonus():.2f}")

    display(n - 1)

display(n)

Problem 2:
Online course Access System
An online learning platform provides 
different levels of course access
create a parent class Course: with
-> Student_name 
create a method:
access_level():
Then create two child classes 
->FreeCourse
Access Level = "Limited Access"
->Premium Course 
Access Level = "Full Access"
write a program:
1.Accept student details 
2.Create objects using inheritance 
3.Print Student access information

input:course_type,student_name

sample:
4
Free Amit
Premium Neha
Free Rohan
Premium Rakesh

output:
Student:Amit
Course_type:Free
Access:Limited Access
'''
class Course:
    def _init_(self,student_name):
        self.student_name = student_name
    
    def access_level(self):
        return "No Access"  # base class default

class FreeCourse(Course):
    def access_level(self):
        return "Limited Access"

class PremiumCourse(Course):
    def access_level(self):
        return "Full Access"

n = int(input())
students = []

for _ in range(n):                                                           #error code incomplete
    course_type, student_name = input().split()
    
    if course_type.lower() == "free":
        student = FreeCourse(student_name)
    else:
        student = PremiumCourse(student_name)
    
    students.append((student, course_type))

# Print output
for student, course_type in students:
    print(f"Student:{student.student_name}")
    print(f"Course_type:{course_type}")
    print(f"Access:{student.access_level()}")


