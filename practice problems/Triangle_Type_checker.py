#problem statement

#Take 3 sides from user and check
#whether triangle is
# 1. Isosceles --> two sides are equal
# 2.Equilateral --> all sides are equal
# 3.scalene --> 3 diff sides

a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter Third number:"))

#If all sides are equal
if a == b and b == c:
    print("Equilateral triangle")
#Two sides should be equal
elif a == b or b == c or a == c:
    print("Isosceles triangle")
else:
    print("scalene")