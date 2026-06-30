'''
Problem 3 — Maximum Festival Crowd
Difficulty: Medium | Topics: Sliding Window, Arrays
Problem Statement
A festival lasts for 
N days. 
A[i] represents number of visitors on day 
Chef wants to select exactly 
i .
K consecutive days for advertisement. Find the
maximum total visitors possible in any window of size 
K .
Input Format
• 
• 
First line contains integer 
◦ 
T
For each test case: 
First line contains integers 
◦ 
Second line contains 
N K
N integers
Output Format
Print the maximum visitors.
Constraints
• 
• 
• 
1 ≤ T ≤ 10
1 ≤ K ≤ N ≤ 2x10^5
1 ≤ A[i] ≤ 10^6
Sample Input
1
6 3
2 5 1 8 2 9
Page 4 of 8
Sample Output
19
Explanation: Window 
[8, 2, 9] has maximum sum 
19 


'''
t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))

    curr = 0

    for i in range(k):
        curr += a[i]

    ans = curr

    for i in range(k, n):
        curr = curr - a[i - k] + a[i]

        if curr > ans:
            ans = curr

    print(ans)