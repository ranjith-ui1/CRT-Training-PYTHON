N = int(input())

for i in range(N):
    print(" " * i,end=" ")

    if i == 0:
        print("* " * N)
    elif i == N - 1:
        print("*")
    else:
        print("*", end=" ")

        spaces = 2 * (N - i) -3
        print(" " * spaces + "*")    

for i in range(N - 2, -1, -1):
    print(" " * i, end=" ")

    if i == 0:
        print("* " * N)
    else:
        print("*", end=" ")

        spaces = 2 * (N - i) -3
        print(" " *  spaces + "*")