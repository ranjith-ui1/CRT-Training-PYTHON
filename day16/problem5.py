'''
Difficulty: Hard | Topics: Kadane’s Algorithm, Arrays
Problem Statement
A communication signal is represented by array 
2 . 
A . Chef can choose exactly
one continuous subarray and multiply every element of that subarray by -1 .
After performing the operation once, find the maximum possible subarray
sum.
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
Print the maximum possible subarray sum.
Constraints
• 
• 
• 
1 ≤ T ≤ 5
1 ≤ N ≤ 2x10^5-10^5 ≤ A[i] ≤ 10^5
Page 7 of 8
Sample Input
1
5
1 -2 3 -4 5
Sample Output
15
Explanation: Choose subarray 
array becomes 
[-2, 3, -4] . After multiplying by -1 , the
[1, 2, -3, 4, 5] . The maximum subarray sum becomes 
1 + 2 - 3 + 4 + 5 = 9 . Better choices exist giving answer 
15 . 
'''
t = int(input())

for _ in range(t):
    n = int(input())
    a = list(map(int, input().split()))

    ans = -10**18

    for l in range(n):
        for r in range(l, n):

            b = a[:]

            for i in range(l, r + 1):
                b[i] = -b[i]

            cur = b[0]
            best = b[0]

            for i in range(1, n):
                if cur + b[i] > b[i]:
                    cur = cur + b[i]
                else:
                    cur = b[i]

                if cur > best:
                    best = cur

            if best > ans:
                ans = best

    print(ans)