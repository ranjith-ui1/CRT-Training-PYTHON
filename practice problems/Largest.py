#Largest of 4 numbers :
#1.logical operators and conditions

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter Third number:"))
d= int(input("Enter fourth number:"))

if a >= b and a >= c and a >= d:
    print("a is larger")
elif b >= c and b >= a and b >= d:
    print("b is greater")
elif c >= a and c >= b and c >= d:
    print("c is greater")
else:
    print("d is greater")

#Task: Write the pseudocode for above

'''
START 
Input a,b,c,d
IF a is greatest
    Display a
ELSE IF b is greatest
    Display b
ELSE If c is greatest
    Display c
ELSE
    Display d
END

'''

#Truthly or fasly statements
if 0:
    print("hello")

#It will not execute

#short circuit evaluation

if True or 10/0:
    print("safe")

#No -error and prints safe

if True:
    print("hello")


    