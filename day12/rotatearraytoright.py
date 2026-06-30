#String Rotation & Array/List Rotation Problems

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    k %= n
    rotated = arr[n - k:] + arr[:n - k]

    print(*rotated)


def reverse(arr, left, right):
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1

t = int(input())

for _ in range(t):
    n, k = map(int, input().split())
    arr = list(map(int, input().split()))

    k %= n

    reverse(arr, 0, n - 1)      # Reverse entire array
    reverse(arr, 0, k - 1)      # Reverse first k elements
    reverse(arr, k, n - 1)      # Reverse remaining elements

    print(*arr)