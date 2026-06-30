'''
Problem 1 — Student Result Analyzer System
Problem Statement
A school wants to analyze student results using Object-Oriented Programming concepts.
Create a base class 
• 
• 
Student with the following private attributes:
__name
__marks → list of marks in subjects
Provide getter methods to access the data.
Create a derived class 
ResultAnalyzer that inherits from 
The derived class must perform the following operations:
1. 
2. 
3. 
4. 
Student .
Find the average marks.
Find the highest mark.
Count how many subjects have marks greater than or equal to 50.
Reverse the student name using string slicing.
Implement the following methods:
get_average()
get_highest()
count_passed_subjects()
reverse_name()
Input Format
• 
• 
• 
First line contains student name
Second line contains integer 
Third line contains 
N representing number of subjects
N space-separated integers representing marks
Output Format
Print in the following format:
Name: <name>
Reversed Name: <reversed_name>
Average: <average>
Highest: <highest_mark>
Passed Subjects: <count>
Constraints
1 <= N <= 20
0 <= marks[i] <= 100
Sample Input
Rahul
5
67 45 89 90 56
Sample Output
Name: Rahul
Reversed Name: luhaR
Average: 69.4
Highest: 90
Passed Subjects: 4
'''
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks

    def get_name(self):
        return self.__name

    def get_marks(self):
        return self.__marks


class ResultAnalyzer(Student):
    def get_average(self):
        marks = self.get_marks()
        return sum(marks) / len(marks)

    def get_highest(self):
        return max(self.get_marks())

    def count_passed_subjects(self):
        return sum(1 for mark in self.get_marks() if mark >= 50)

    def reverse_name(self):
        return self.get_name()[::-1]


name = input().strip()
n = int(input())
marks = list(map(int, input().split()))

student = ResultAnalyzer(name, marks)

print("Name:", student.get_name())
print("Reversed Name:", student.reverse_name())
print("Average:", student.get_average())
print("Highest:", student.get_highest())
print("Passed Subjects:", student.count_passed_subjects())