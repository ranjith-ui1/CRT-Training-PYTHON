#zig-zag number wave
N = int(input())
for i in range(1,N+1):
    if i % 2 == 1:
        for j in range(1,i+1): # odd row --> increasing order
            print(j, end=" ")
    else:
        for j in range(i,0, -1): # even --> decreasing order
            print(j, end=" ")
    print()