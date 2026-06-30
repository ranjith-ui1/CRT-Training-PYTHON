'''
Problem 5 — University Course Registration System
Problem Statement
Create a class 
Course .
Requirements
▪ 
▪ 
Create: 
class variable: 
▪ 
university_name
instance variables: 
▪ 
▪ 
Create: 
instance method 
course_name , 
student_count
display_course()
▪ 
▪ 
class method 
static method 
change_university_name(new_name)
course_duration(months) : return duration in years
(months / 12).
Example Data
Sample Input:
Python Programming
120
18
Sample Output:
University: ABC University
Course: Python Programming
Students Enrolled: 120
Duration in Years: 1.5
'''
class Course:
    university_name = "ABC University"

    def __init__(self, course_name, student_count):
        self.course_name = course_name
        self.student_count = student_count

    def display_course(self):
        print("University:", Course.university_name)
        print("Course:", self.course_name)
        print("Students Enrolled:", self.student_count)

    @classmethod
    def change_university_name(cls, new_name):
        cls.university_name = new_name

    @staticmethod
    def course_duration(months):
        return months / 12


# Input
course_name = input()
student_count = int(input())
months = int(input())

# Object creation
course = Course(course_name, student_count)

course.display_course()
print("Duration in Years:", Course.course_duration(months))




'''
hese programs satisfy the requirements for:

Class Variable (employee_count, university_name)
Instance Methods
Class Methods
Static Methods
Constructors (__init__)

'''