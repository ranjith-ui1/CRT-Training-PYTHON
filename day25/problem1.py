'''
n = int(input())
for i in range(1,n):
    for j in range(i+1):
        print("",end="")
        for k in range(n-i):
            print("*",end="")
'''
n = int(input())

for i in range(n, 0, -1):
    print("* " * i)