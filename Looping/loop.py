'''
what is a loop?
A loop is used to repeat the block of code
Instead of writing the logics again and again
we will repeat the code.

print("Hello")
print("Hello")
print("Hello")
print("Hello")


'''
#Looping ---2 types
#    /        \
# for       while

'''
for ---> used when num of iterations are known
while --> num of iterations are known

Benefits:
1.Reduces the code duplication & complexities
2.Save time
3.Make our programs very efficient
4.Helps in the automation

                    Execution flow loops
                            
                           start
                             |
                             condition check
                             |
                             True --->Execute the block
                             |
                             Repeat
                             |
                             False ---> stop

'''
#For loop: it iterates on the sequences
#list,tuple,range,strings

'''
c- programming

for(i = 0; i < n; i++){
    i = 0 initialization
    i < n ---> condition
    i++   --->  increment
    }

python :
list --> collection of ordered elements #sequence
List ---> [,,,,]
list is mutable

'''
'''
frnds = ["Rajesh","suresh","ramesh"] #sequence 

#syntax:

#for var in sequence:
#   statements
for i in frnds:

for frnd in frnds:
    print(frnd)  

#2nd way ?

#range(start,end-1,step)
#range (1,11)

for i in range(5):
    print(i)

for i in range(1,16):
    print(i)

#Task:Muliplication table of -5
for i in range(1,11):
    print("5*", i ,"=", i*5 )

#Task: sum of numbers (1,6) 1+2+3+4+5 ->15
total  = 0
 
 
for i in range(1,11):
    total +=i
print(total)


#Task : s = "Ranjith" now count char in your name using for using for loop

word = "Elephant"
char_count ={}

for i in word:
    if i in char_count:
        char_count[i] +=1
    else:
        char_count[i] = 1   
print(char_count)

#use for loop and print only
#even numbers upto 20
#dont write even num logic

for i in range(2,20,2):
    print(i)

#Reverse of the sequence 
#1 ,  11---> 11,1,-1 

for i in range(11,1,-1):
    print(i)

#while --->

#syntax

#while condition
# statements

#Example:

i = 1

while i<=5:
    print(i)
    i +=1

while True:
    print("run forever")
'''
'''
#sum of numbers --using while
#do sum until the input is 0


num = int(input()) #5
num = int(input(5))
num = int(input(10))
num = int(input(16))
num = int(input(0))
total = 0

while num !=0:
    total +=num
    num = int(input(01))

    

print(total)
'''

#Example - 2:
#print the even numbers from 2 - 20?
 
num = 2

while num<=20:
    print(num)
    num = num + 2

    

