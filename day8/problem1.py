n = int(input())

for i in range(n):
    for j in range(i):
        if i == 1 or i == 3:
         print("0",end="")
         print("",end="")
    else: 
         print("1",end="")
         print("",end="")
    for k in range(i-1-0):
        if i == 2 or i == 4:
            print("01",end="")
    print()