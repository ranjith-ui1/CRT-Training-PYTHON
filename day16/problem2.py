'''
Problem 2 — Locked Characters
Difficulty: Easy-Medium | Topics: Strings, Two Pointers
Problem Statement
Chef has a string 
S consisting of lowercase letters. He can remove characters
only from the beginning or the end of the string. Find the minimum number
of removals required so that the remaining string becomes a palindrome.
Input Format
• 
• 
First line contains integer 
T
For each test case: One line containing string 
Output Format
Print minimum removals.
Constraints
• 
• 
1 ≤ T ≤ 20
1 ≤ |S| ≤ 10^5
Sample Input
1
abca
S
Sample Output
1
Page 3 of 8
Explanation: Removing 
'b' gives 
"aca" which is a palindrome.
'''
t = int(input())

for _ in range(t):
    s = input().strip()
    n = len(s)

    longest = 1

    for i in range(n):
        for j in range(i, n):
            left = i
            right = j
            pal = True

            while left < right:
                if s[left] != s[right]:
                    pal = False
                    break
                left += 1
                right -= 1

            if pal:
                length = j - i + 1
                if length > longest:
                    longest = length

    print(n - longest)