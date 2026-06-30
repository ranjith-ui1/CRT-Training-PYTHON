'''
Create class Employee with:
emp_id
name
skills (list)
Read N employees and store in a list.
Use a set to collect all unique skills.
Find employee with maximum number of skills.
Print employees having "Python" skill.
Remove duplicate skills using:
'''
class Employee:
    def __init__(self, emp_id, name, skills):
        self.emp_id = emp_id
        self.name = name
        self.skills = list(set(skills))  # remove duplicates


n = int(input())

employees = []
all_skills = set()

for _ in range(n):
    emp_id = input()
    name = input()
    skills = input().split(",")

    emp = Employee(emp_id, name, skills)
    employees.append(emp)

    all_skills.update(emp.skills)

print("Unique Skills Count:", len(all_skills))

max_emp = max(employees, key=lambda e: len(e.skills))
print("Employee With Maximum Skills:", max_emp.name)

print("Employees Knowing Python:")
for emp in employees:
    if "Python" in emp.skills:
        print(emp.name)