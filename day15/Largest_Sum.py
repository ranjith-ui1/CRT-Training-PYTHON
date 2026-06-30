'''
1. Split Array Largest Sum
Problem Statement
Given an integer array 
nums and an integer 
k , split 
nums into 
k non-empty
contiguous subarrays such that the largest sum among these subarrays is
minimized. Return the minimized largest sum.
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
Print the minimized largest subarray sum.
Constraints
1 ≤ N ≤ 10^5
1 ≤ nums[i] ≤ 10^6
1 ≤ K ≤ N
Visible Test Cases
Test Case 1
Input:
5
7 2 5 10 8
2
Output: 
18
Test Case 2
Input:
5
1 2 3 4 5
2
Output: 
9
Approach to Solve
• 
• 
Binary Search on answer
Greedy partition validation
'''
n = int(input())
nums = list(map(int, input().split()))
k = int(input())

left = max(nums)
right = sum(nums)

while left < right:
    mid = (left + right) // 2

    parts = 1
    current_sum = 0

    for num in nums:
        if current_sum + num > mid:
            parts += 1
            current_sum = num
        else:
            current_sum += num

    if parts <= k:
        right = mid
    else:
        left = mid + 1

print(left)