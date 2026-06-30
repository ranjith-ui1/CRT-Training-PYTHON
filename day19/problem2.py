'''
Problem 2 — Employee Counter Using Class Variable
Problem Statement
Create a class 
Employee to manage employee records.
Requirements
▪ 
▪ 
▪ 
▪ 
Create: 
instance variables: 
▪ 
▪ 
class variable: 
name , 
salary
employee_count
Every time an object is created, increase employee count.
Create: 
instance method 
display_employee()
▪ 
class method 
created.
Example Data
Sample Input:
total_employees() to display total employees
Employee("Arun", 50000)
Employee("Sneha", 65000)
Sample Output:
Employee Name: Arun
Salary: 50000
Employee Name: Sneha
Salary: 65000
Total Employees: 2
'''
class Employee:
    employee_count = 0

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.employee_count += 1

    def display_employee(self):
        print("Employee Name:", self.name)
        print("Salary:", self.salary)

    @classmethod
    def total_employees(cls):
        print("Total Employees:", cls.employee_count)


# Creating objects
emp1 = Employee("Arun", 50000)
emp2 = Employee("Sneha", 65000)

emp1.display_employee()
emp2.display_employee()
Employee.total_employees()