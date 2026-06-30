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
class Student:
    def __init__(self, roll_no, name, attendance):
        self.roll_no = roll_no
        self.name = name
        self.attendance = attendance

    def attendance_percentage(self):
        present = self.attendance.count('P')
        return (present / len(self.attendance)) * 100

    def longest_streak(self):
        current = 0
        maximum = 0

        for ch in self.attendance:
            if ch == 'P':
                current += 1
                maximum = max(maximum, current)
            else:
                current = 0

        return maximum


n = int(input())

students = []

for _ in range(n):
    roll_no = input()
    name = input()
    attendance = input()

    students.append(Student(roll_no, name, attendance))

print("Attendance Percentage:")

for s in students:
    print(s.name, ":", round(s.attendance_percentage(), 2), "%")

print("Students Below 75%:")

for s in students:
    if s.attendance_percentage() < 75:
        print(s.name)

topper = max(students, key=lambda x: x.attendance_percentage())

streak_holder = max(students, key=lambda x: x.longest_streak())

print("Attendance Topper:", topper.name)
print("Maximum Streak Holder:", streak_holder.name)