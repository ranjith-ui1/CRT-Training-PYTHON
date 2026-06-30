# mobile battery warning
B = int(input("Enter the initial battery percentage: "))
H = int(input("Enter the battery usage per hour: ")) 

x = 0
while(B >= 20):
    B = B - H
    x = x + 1
print(x)
print(B)
