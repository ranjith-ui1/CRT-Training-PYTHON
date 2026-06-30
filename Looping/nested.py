'''
nested loop: loop inside the loop

first loop: outer loop ---> row
second loop: inner loop ---> column

'''
'''
#Example:
i = 1

while i<=3:
    
    j = 1
    while j<=2:
        print(i,j) #Iteration = 1 (1,1) (1,2)
                   #Iteration = 2 (2,1) (2,2)
                   #Iteration = 3 (3,1) (3,2)      
        j = j + 1
    i = i + 1
'''
'''
#For loop:

for outer in range():
    for inner in range():
        #code
'''
'''
#for every row:
    for every student in that row:
    #greet the student
'''
#How nested loop works using for :
'''
for i in range(1,4):

    for j in range(1,3):

        print(i,j)
'''
#outer loop runs once
    #Inner loop runs completely
#outer loop runs twice 
    #Inner loop runs completely

#why nested loops are used ?
#1.pattern problems
#2.matrix operations
#3.Tables
#4.Games
#5.Grid systems
#6.Comparing the elements
'''
#Task: square-star patterns

*****
*****
*****
*****

'''
'''
for row in range(1,5):

    for col in range(1,5):

        print("*",end=" ")

    print()   
'''

''''
for row in range(4):           #row = 1
   
    for col in range(4):       #col = 3

        print("*", end=" ")    # * * * *
                               # * * * *
    print()     
'''

'''
#Example -2  right angle triange
# *
# * *
# * * *
# * * * *
# * * * * *

for row in range(1,6):

    for col in range(row):

         print("*",end=" ")

    print()
'''
'''
#Example-3
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5

for row in range(1,6):

    for col in range(1,row+1):
        
        print(col,end=" " )

    print()
'''
'''
for row in range(5,0,-1):

    for col in range(row):
        
        print("*",end=" ")

    print()

'''

#Example-5

#1
#2 2
#3 3 3
#4 4 4 4
#5 5 5 5 5

'''
n = int(input("Enter the number"))

for i in range(1,6):

    for j in range(i):

        print(i, end=" ")
    print()
'''
'''
#Example-6

#5 4 3 2 1
#5 4 3 2
#5 4 3
#5 4
#5

n =int(input("enter the number"))

for row in range(n):
    for col in range(n,row, -1): 

        print(col,end=" ")
    print() 
'''
'''
#Example-7

A
B C
D E F
G H I J


'''
'''
#Alphabet ASCII
#A ----> 65
n = int(input("Enter the number:"))
ch = 65
for row in range(1,n+1):          #row = 1 2 3 4 5
    for col in range(row):        #row = 0,1,2,3,4
        
        print(chr(ch),end=" ")
        ch = ch + 1
    print()
'''
'''
Example-8

1
1 3
1 3 5 
1 3 5 7


'''
'''
n = int(input("Enter the number:"))
for row in range(1,n):
    for col in range(1,row):
        odd = 2*col-1
        print(odd,end=" ")
    
    print()
'''
'''
Example-9

        *
       * *
      * * *
     * * * *   
    * * * * *

'''
n = int(input("Enter the number:"))

for i in range(1,n+1):

    for j in range(n-i):
        print(" ",end="")

    for k in range(i):
        print("*", end =" ")
    print()