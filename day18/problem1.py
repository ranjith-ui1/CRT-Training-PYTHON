'''
Problem 1 — Cyclic Iterator Sum
Problem Statement
Rahul creates an iterator for an array of integers and repeatedly accesses elements in cyclic
order. Given an array of size N and an integer K , print the sum of the first K elements. 
The iterator restarts from the beginning after reaching the last element.
iterator restarts from the beginning after reaching the last element.


Input Format
• First line contains integer T (test cases).
• For each case: 
◦ Line 1: Two integers N and K .
◦ Line 2: N space-separated integers.


Constraints
1 ≤ T ≤ 100 | 1 ≤ N ≤ 10^5 | 1 ≤ K ≤ 10^9 | 1 ≤ Ai ≤ 10^4


Sample Input
2
3 5
1 2 3
4 7
5 1 2 4


Sample Output
9
20


Explanation: Case 1: Sequence generated is 
1, 2, 3, 1, 2 . Total sum = 9.
'''
t = int(input())
for _ in range(t):
    n,k = map(int,input().split())
    arr = list(map(int, input().split()))
    total_sum = sum(arr)
    cycles = k//n
    rem = k%n
    ans = cycles*total_sum+sum(arr[:rem])
    print(ans)