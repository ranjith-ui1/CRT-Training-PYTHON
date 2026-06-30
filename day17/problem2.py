'''
Problem 2 — Recursive Binary Conversion
Difficulty: Medium
PROBLEM STATEMENT
Given a decimal number 
N, recursively print its binary representation.
Do not use built-in binary conversion functions.
INPUT FORMAT
• 
A single integer 
N
OUTPUT FORMAT
Print binary representation of 
CONSTRAINTS
0 ≤ N ≤ 10^9
N.
EXAMPLE
Input:
10
Output:
1010
Page 2
EXPLANATION
Binary representation of 
10 is 
1010
'''
def binary(n):
    if n > 1:
        binary(n // 2)
    print(n % 2, end='')

# Input
n = int(input())

# Output
if n == 0:
    print(0)
else:
    binary(n)
