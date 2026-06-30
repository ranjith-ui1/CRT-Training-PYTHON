n = int(input())
arr = list(map(int, input().split()))
k = int(input())

k %= n  # Handle cases where K > N

rotated = arr[-k:] + arr[:-k] if k != 0 else arr

print(*rotated)