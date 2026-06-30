'''
Problem 3 — Recursive GCD Finder
Difficulty: Medium
PROBLEM STATEMENT
Given two integers 
A and 
B, recursively find their Greatest Common Divisor (GCD).
Use Euclid’s recursive algorithm.
INPUT FORMAT
• 
Two space-separated integers 
OUTPUT FORMAT
Print the GCD of 
A and 
CONSTRAINTS
1 ≤ A, B ≤ 10^9
B.
A and 
B
EXAMPLE
Input:
48 18
Output:
6
EXPLANATION
Using Euclid Algorithm:
gcd(48,18)
→ gcd(18,12)
Page 4
→ gcd(12,6)
→ gcd(6,0)
→ 6
'''
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

# Input
a, b = map(int, input().split())

# Output
print(gcd(a, b))