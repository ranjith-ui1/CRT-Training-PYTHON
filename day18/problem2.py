'''
Problem Statement
A password generator yields characters from a string S . Generate a password of length K by
repeating the string. If the string ends, restart from the beginning. Print the final password.

Input Format
• First line contains T .
• For each case: Line 1: String S , Line 2: Integer K .

Constraints
1 ≤ T ≤ 100 | 1 ≤ |S| ≤ 100 | 1 ≤ K ≤ 10^5
Sample Input
2
abc
7
xy
5
Sample Output
abcabca
xyxyx

'''
t = int(input())
for _ in range(t):
    s = input()
    k = int(input())
    password =""
    for i in range(k):
        password = password + s[i%len(s)]
    print(password)