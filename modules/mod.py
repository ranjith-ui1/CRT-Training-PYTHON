# '''
# Module:
# a module is simply a python file containing code

# why?
# 1.large file
# 2.hard to maintain
# 3.difficult to reuse


# modules:
# reusability
# organization
# readability
# collabration
# '''
# import calculator

# print(calculator.add(1,2))
# print(calculator.sub(10,5))

# #Task: create a module named as greeting

# import greeting

# greet1 = greeting.greet()
# greet2 = greeting.Bye()
# print(greet1)
# print(greeting.greet())
# print(greeting.Bye())

# #Task:
# #from Looping import new
# #print(new.hello())

# #built in modules:
# import math
# print(math.sqrt(33))
# print(math.factorial(5))

# #import random
# #print(random.triangular(5))

# #from import sqrt,pow
# from math import sqrt,pow
# print(sqrt(3))
# print(pow(2,2))

# import math
# import random
#  #(or)
# import math,random

# #all the attributes from math
# from math import *

# # from Looping.new import new
# # new.hello()

# #collection of modules is called package 

# import datetime as dt
# print(dt.datetime.now())

# '''
# Module   Meaning
# 1.math   Mathematics
# 2.random  Random values
# 3.datetime Date & Time
# 4.os       Operating System
# 5.sys       python runtime
# '''
# #help("modules")

# '''
# #package:
# is a folder containing multiple modules

# school?  --> package
#   student.py
#   teacher.py
#   management.py

# '''
# from school import student
# student.show_student()
# '''
# #main.py --> from school import student
# #__init__.py
# purpose:
# special file used to identify package
# 1.marks directory as package
# 2.Runs initialization code
# 3.controls the import
# '''
# #importing 
# from school.student import show_student
# show_student()



#chat gpt --> ai
# from school import show_student
# show_student()

# # Method 2: Import whole module
# import school
# school.show_student()

# # Method 3: If you have a class Student in school.py
# from school import Student
# s = Student()
# s.show_student()

#builtin methods
# import math
# #round upward
# print(math.ceil(5.2))

# #floor() -->
# print(math.floor(5.2))


# #constants
# print(math.pi)
# print(math.e)

# #Task:Area of a circle
# r = 7
# import math 
# r = 7
# area= math.pi*r*r
# print(area)

# #Random builtin methods
# #used for random values

# #randint()
# import random
# print(random.randint(1,100))

# #choice
# import random
# fruits =["Apple","Banana","pineapple"]
# print(random.choice(fruits))

# #random() --> 0.0 - 1.0
# print(random.random())

# #shuffle
# cards = [1,2,3,4]
# print(random.shuffle(cards))
# print(cards)

# #Task: Build the dice simulator
# import math
# print(random.randint(1,6))


# #date?
# import datetime
# print(datetime.date.today())

# #custom date
# d= datetime.date(2026,6,18)
# print(d)

# #Build the age calculator
# import datetime
# birth_year =2004
# current_year = datetime.date.today().year
# print(current_year - birth_year)

# import os
# print(os.getcwd())
# #mkdir --> make directory
# print(os.mkdir("pythonclass"))

# #change the name(rename)
# os.rename("pythonclass","2027batch")

# print(os.listdir())

# # #remove directory
# # os.rmdir("2027Batch")

#Task:Display all the fields in a dir
import os
files = os.listdir()

for file in files:
    print(file)

#module - SYS
#provides the information about
#python interpreter
import sys
print(sys.version)

import sys
print(sys.exit())

import sys
print(sys.path())