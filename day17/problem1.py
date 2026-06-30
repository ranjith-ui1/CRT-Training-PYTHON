'''
Problem 1 — Recursive Array Product
Difficulty: Medium
PROBLEM STATEMENT
Given an array of 
Do not use loops.
N integers, recursively calculate the product of all elements.
INPUT FORMAT
• 
• 
First line contains integer 
Second line contains 
OUTPUT FORMAT
N
N space-separated integers
Print the product of all elements.
CONSTRAINTS
1 ≤ N ≤ 20
1 ≤ arr[i] ≤ 100
EXAMPLE
Input:
5
1 2 3 4 5
Output:
120
Page 1
EXPLANATION
1 x 2 x 3 x 4 x 5 = 120
'''
def product(arr, n):
    if n == 0:
        return 1
    return arr[n - 1] * product(arr, n - 1)

# Input
n = int(input())
arr = list(map(int, input().split()))

# Output
print(product(arr, n))
'''
This function calculates the product (multiplication) of all elements in the array using recursion.

arr → the list of numbers.
n → how many elements to consider from the beginning of the array.
'''