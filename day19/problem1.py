'''
Problem 1 — Student Information System
Problem Statement
Create a class Student to store and display student details.

Requirements
Create instance variables: name , roll_no , marks
Use constructor to initialize values.
Create an instance method display_details() to print student details.
Create another instance method is_passed() : 
return "Passed" if marks >= 35
otherwise return "Failed"

Example Data
Sample Input:
Rahul
101
78

Sample Output:
Name: Rahul
Roll No: 101
Marks: 78
Result: Passed
'''
'''
Alogrithm:

Create a class Student.
Define a constructor __init__() to initialize:
name
roll_no
marks
Create a method display_details() to print student information.
Create a method is_passed():
If marks >= 35, return "Passed".
Otherwise, return "Failed".
Take input from the user for name, roll number, and marks.
Create a Student object using the input values.
Call display_details() to show the student's details.
Print the result returned by is_passed().
'''
#create a class  --> Student
class Student:
    #create a constructor
    def __init__(self,name,roll_no,marks):
        #instance variables
        self.name = name
        self.roll_no = roll_no
        self.marks = marks
    #instance method
    def display_details(self):
        print("Name:",self.name)
        print("Roll No:",self.roll_no)
        print("Marks:",self.marks)
    #instance method   
    def is_passed(self):                                        #def is_passed(self,marks)
        if self.marks >= 35:
            return "passed"
        else:
            return "Failed"
#Input    
name = input()
roll_no = int(input())
marks = int(input())

#Create object
s1 = Student(name, roll_no, marks)  
#display details           
s1.display_details()
print("Result:", s1.is_passed())                                    #s1.is_passed(marks)