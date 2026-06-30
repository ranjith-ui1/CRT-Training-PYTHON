#Leap year ---?
#write a program to check whether in a given year
#is leap or not 
#conditions 
#1.divisible by 400
#or divisible by 4
#and should not divisible by 100

num = int(input("Enter the year:"))
if num % 400 == 0:
    print("it is a leap year")
elif num % 100 != 0:
    print("it is a leap year")
else:
    print("it is not a leap year")
