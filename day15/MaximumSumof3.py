'''
2. Maximum Sum of 3 Non-Overlapping Subarrays
Problem Statement
Given an integer array 
of length 
nums and integer 
k , find three non-overlapping subarrays
k having maximum total sum. Return the starting indices of the three
subarrays. If multiple answers exist, return lexicographically smallest answer.
Input Format
• 
• 
• 
First line contains integer 
Second line contains 
N
N space-separated integers
Third line contains integer 
K
Output Format
Print 3 space-separated indices.
Constraints
1 ≤ N ≤ 2x10^4
1 ≤ nums[i] ≤ 10^5
1 ≤ K ≤ N/3
Visible Test Cases
Test Case 1
Input:
8
1 2 1 2 6 7 5 1
2
Output: 
0 3 5
Test Case 2
Input:
9
4 5 10 6 11 17 4 5 6
1
Output: 
2 4 5
Approach to Solve

.Prefix Sum
.Sliding Window
.Left/Right best window tracking
'''
n = int(input())
nums = list(map(int, input().split()))
k = int(input())

window = []

s = sum(nums[:k])
window.append(s)

for i in range(k, n):
    s += nums[i] - nums[i-k]
    window.append(s)

m = len(window)

left = [0] * m
best = 0

for i in range(m):
    if window[i] > window[best]:
        best = i
    left[i] = best

right = [0] * m
best = m - 1

for i in range(m-1, -1, -1):
    if window[i] >= window[best]:
        best = i
    right[i] = best

ans = [0, 0, 0]
max_sum = 0

for mid in range(k, m-k):

    l = left[mid-k]
    r = right[mid+k]

    total = window[l] + window[mid] + window[r]

    if total > max_sum:
        max_sum = total
        ans = [l, mid, r]

print(ans[0], ans[1], ans[2])