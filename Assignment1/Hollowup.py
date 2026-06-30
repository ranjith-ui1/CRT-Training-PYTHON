#HOLLOWUP
'''
n = int(input("Enter the number: "))
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")

    for k in range(i+1):
        print("*", end=" ")
    print()
'''
#HolloWdown
'''
n = int(input("Enter the number: "))

for i in range(n):
    for j in range(i):
        print(" ",end="")
    for k in range(n-i):
        print("*",end=" ")
    print()
'''


n = int(input("Enter the number: "))
for i in range(n):
    for j in range(i):
        print(" ", end="")
    for k in range(n-i):
        if i == 0 or k == 0 or k == n-i-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()


n = int(input("Enter the number: "))
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")
    for k in range(i+1):
        if k == 0 or k == i or i == n-1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()   


'''
n = int(input("Enter the number: "))

for i in range(n):
    for j in range(i):
        print(" ", end=" ")
    for k in range(n-i):
        if i== 0 or k == 0 or k == n-i-1:
            print("*", end=" ")
            print(" ", end=" ")
for i in range(n):
    for j in range(n-i-1):
        print(" ", end=" ")
    for k in range(i+1):
        if k == 0 or i == 0 or i == n-1:
            print("*", end=" ")
            print(" ", end=" ")
print()
'''
'''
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
'''
'''
x = 10
y = 3
print(x // y)
'''
'''
a = 5
a += 2*3
print(a)
'''
'''
print(bool(0))
'''
'''
x = 2
if x > 5:
    print ("A")
elif x > 1:
    print("B")
else:
    print("C")
'''
'''
x = 5
if x > 2:
    print("Hi")
print("Bye")
'''
'''
print(type(10.5))
'''
'''
x = 10
while x > 7:
    print (x)
    x -= 1
'''

#Robo Energy

n = int(input("Enter the number: "))
energy = 0
for i in range(1,n+1):
    if i % 2 == 0:
        energy += 5
    if i % 3 == 0:
        energy -= 2
print(energy)
