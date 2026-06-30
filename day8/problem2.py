n = int(input())

for i in range(1,6):                                    #11111111
    for j in range(i):
        print((i+j) %2,end="")
    print()