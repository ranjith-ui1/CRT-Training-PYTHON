'''
3. Sliding Window Median
Problem Statement
Given an integer array 
nums and integer 
k , there is a sliding window of size 
moving from left to right. For every window position, return the median of the
current window.
k
Input Format
• 
• 
• 
First line contains integer 
Second line contains 
N
N integers
Third line contains integer 
K
Output Format
Print medians separated by spaces.
Constraints
1 ≤ N ≤ 10^5-10^5 ≤ nums[i] ≤ 10^5
1 ≤ K ≤ N
Visible Test Cases
Test Case 1
Input:
8
1 3 -1 -3 5 3 6 7
3
Output: 
1 -1 -1 3 5 6
Test Case 2
Input:
5
1 2 3 4 5
2
Output: 
1.5 2.5 3.5 4.5
'''
n = int(input())
nums = list(map(int, input().split()))
k = int(input())

for i in range(n - k + 1):

    window = nums[i:i+k]
    window.sort()

    if k % 2 == 1:
        median = window[k//2]
    else:
        median = (window[k//2 - 1] + window[k//2]) / 2

    print(median, end=" ")