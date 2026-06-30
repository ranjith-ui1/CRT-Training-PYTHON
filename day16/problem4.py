'''
Problem 4 — Balanced Transfer
Difficulty: Medium-Hard | Topics: Prefix Sum, Arrays, Two Pointers
Problem Statement
You are given an array 
sum of elements from 
A of size 
0 to 
N . A split index 
i is called balanced if the
i equals the sum of elements from 
Find the total number of balanced split indices.
Input Format
• 
• 
First line contains integer 
◦ 
T
For each test case: 
First line contains integer 
◦ 
Second line contains 
N
N integers
Output Format
Print count of balanced indices.
Constraints
• 
• 
• 
1 ≤ T ≤ 10
1 ≤ N ≤ 10^5-10^9 ≤ A[i] ≤ 10^9
Sample Input
1
5
2 3 5 0 5
i+1 to 
N-1 .
Page 6 of 8
Sample Output
2
Explanation: Balanced splits exist after indices: 
1 and 2 . 
'''
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    total = sum(a)
    prefix = 0
    count = 0

    for i in range(n - 1):
        prefix += a[i]
        suffix = total - prefix

        if prefix == suffix:
            count += 1

    print(count)