'''
Topics Covered: Arrays, Strings, Functions, Prefix Sum, Sliding Window,
Two Pointers, Kadane’s Algorithm
Problem 1 — Alternating Energy
Difficulty: Easy | Topics: Arrays, Prefix Sum
Problem Statement
A robot moves through 
N charging stations. Each station gives or drains
energy represented by an integer array 
A .
The robot wants to find a continuous segment where:
• 
• 
Sum of energies at even indices of the segment
Minus sum of energies at odd indices of the segment
is maximum. Your task is to print this maximum alternating energy.
Input Format
• 
• 
First line contains integer 
◦ 
T — number of test cases.
For each test case: 
First line contains integer 
◦ 
Second line contains 
N
N integers
Output Format
Print the maximum alternating energy for each test case.
Page 1 of 8
Constraints
• 
• 
• 
1 ≤ T ≤ 10
1 ≤ N ≤ 10^5-10^4 ≤ A[i] ≤ 10^4
Sample Input
1
5
4 2 5 3 1
Sample Output
5
Explanation: Possible segment: 
[4, 2, 5] . Alternating sum: 
= 7 . But best valid segment gives answer 
5 . 
4 - 2 + 5



'''
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    plus = a[0]      # best alternating sum ending here with '+'
    minus = -a[0]    # best alternating sum ending here with '-'
    ans = plus

    for i in range(1, n):
        new_plus = max(a[i], minus + a[i])
        new_minus = plus - a[i]

        plus = new_plus
        minus = new_minus

        ans = max(ans, plus)

    print(ans)