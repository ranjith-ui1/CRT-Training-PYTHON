#binary stair pattern
N = int(input())
print("The binary staircase pattern:",N)
for i in range(1, N+1):

    for j in range(i):
        if j % 2 == 0:
            print(1, end=" ")
        else:
            print(0, end=" ")
    print()


