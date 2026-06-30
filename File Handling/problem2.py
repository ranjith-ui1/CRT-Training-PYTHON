'''
A company wants to generate employee salary reports
write a program to:
1.Accept employee details
2.store them in employee.txt
3.calculate total salary expenditure
(total = 0 + salary)
4.display employee report:5000

Sample Input:
Enter the emp name:Ranjith
Enter the salary:50000

output:
Employee Report
Ranjith 50000
Total Expenditure
'''
class EmployeeReport:
    def add_employee(self):
        try:
            name = input("Enter the name:")
            salary = float(input("Enter the salary:"))
            with open("employee.txt","a") as file:
                file.write(name + "" + str(salary)+"\n")
            print ("Employee added")
        except ValueError as e:
            print("Invalid input",e)
    def generate_report(self):
        total = 0
        try:
            with open("employee.txt","r") as file:
                print("\n--- Employee Report ---")
                for line in file:
                    name, salary = line.split()
                    print(f"Name :{name},Salary :{salary}")
                    total +=float(salary)
            print("Total Expenditure:",total)
        except FileNotFoundError as e:
            print("Employee file missing",e)
obj = EmployeeReport()
obj.add_employee()
obj.generate_report()
