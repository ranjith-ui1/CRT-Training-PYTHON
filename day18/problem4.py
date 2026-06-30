'''
Problem 4 — OOP Library Fine System
Problem Statement
Calculate the total fine for delayed days 
• First 5 days: ₹2 per day
• Next 5 days: ₹5 per day
•Days beyond 10: ₹10 per day


Input Format
D based on the following rules:
• First line contains integer T .
• For each case, print the total fine.

Constraints
1 ≤ T ≤ 10^5 | 0 ≤ D ≤ 10^6                                                              
Sample Input
4
3
7
12
0
Sample Output
6
20
55
0
'''
t = int(input())                            #4 --> 0,1,2,3 -->3,7,12,0
for _ in range(t):
    d = int(input())
    if d <=5:
        fine = d*2
    elif d <=10:
        fine =5*2 + (d-5)*5
    else:
        fine=5*2 + 5*5 + (d - 10)*10
    print(fine)