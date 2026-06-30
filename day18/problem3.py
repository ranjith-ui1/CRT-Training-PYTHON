'''
Problem 3 — Decorated Attendance
Problem Statement
A school uses a special attendance decorator system. Attendance is valid only if:
• Attendance percentage is ≥ 75
• Medical leave count is ≤ 2
Given 1 to N students, determine if they are Allowed or Not Allowed.

Input Format
• First line: N.
• Next N lines: StudentName Percentage MedicalLeaveCount .

Constraints
1 ≤ N ≤ 10^5 | 0 ≤ P ≤ 100 | 0 ≤ M ≤ 10

Sample Input
3
Aman 80 1
Ravi 72 0
Priya 90 3


Sample Output
Aman Allowed
Ravi Not Allowed
Priya Not Allowed

'''
n = int(input())
for _ in range(n):
    name,percentage,medical_leave = input().split()
    percentage = int(percentage)
    medical_leave = int(medical_leave)
    if percentage >=75 and medical_leave <=2:
        print(name,"Allowed")
    else:
        print(name,"Not Allowed")