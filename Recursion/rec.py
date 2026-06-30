'''
what is Recursion? 
Recursion is programming technique where
a function calls itself to sovle smaller versions of  the
same problem

function -> calls itself --> again --> again

def hello(n):
    print(hello)

hello()

1.Base case
condition where the recursion stops

2.Recursive case
function calls itself with a smaller input

'''
def hello(n): 
    if n==0:      #Base condition
        return
    print("Hello")
    #recursive call 
    hello(n-1)
hello(5)

'''
Call Stack: LIFO(Last in First out)
stores fuction calls in memory 


Every function call:

gets added to stack
removed after the completion
def func1():
    print("func1")
    func2()
def func2():
    print("func2")
func1
'''
def count(n):
    if n == 0:
        return
    print("Before:",n)
    count(n-1)
    print("After:",n)
count(5)

#added in stack and removed from stack if work is done

#code Before recursive call:
#--> executes while going down
#code after recursive call
#-->Executes while returning

'''
5! = 5  *  4   *  3   *  2  *  1
    (n-1)!*(n-2)........n
fact(n)  = fact(n-1)*n
'''
'''
def factorial(n):
    if n == 0 or n == 1: 
        return 1
    return n*factorial(n-1)
print(factorial)
print(factorial(5))
'''
#Task: sum of N numbers
def sum(n):
    if n == 1 :
        return 1
    return n+sum(n-1)
    
print(sum(10))


#Fibonacci
def  fibonacci(n):
    if n <= 1 :
        return n
    return fibonacci(n-1)+fibonacci(n-2)
print(fibonacci(5))

#Reverse a string
def string(n="Ranjith"):                                        #rev of string = reverse of rest + first element
    
    if n == "":
        return ""
    return n[-1]+string(n[:-1])
print(string("Ranjith"))


#problem:4
#Given with n = 1234
#perform the sum of all the digits
#1234 = 1+2+3+4
def sum(n):
    if n == 0:
        return 0
    return n%10 + sum(n//10)
print(sum(1234))

#problem:5
#check palindrome string using recursion 
#Input: "MADAM"
#output: True
def palindrome(s):
    if s[0] == s[-1]:                          #if len(s) <= 1:
        return True                            #return True
    if s[0] != s[-1]:
        return False
    return palindrome(s[1:-1])
print(palindrome("MADAM"))

#problem:6
#print the numbers from N + 1
#N = 5
#5 4 3 2 1
def num(n):
    if n == 0:
        return
    print(n, end=' ')
    num(n - 1)
n = 5
num(n)

'''
problem:5 
Find the largest element in an array
using recursion

Input:[3,9,2,15,7]
output: 15
'''
def find_max(arr,n):
    if n == 1:
        return arr[0]
    return max(arr[n-1],find_max(arr,n-1))
print(find_max(arr=[3,9,2,15,7],n=5))

'''
problem:6
check arr is sorted or not using recursion
input:[1,2,3,4,5]
output:True

'''
def is_sorted(arr, i=0):
    if i >= len(arr) - 1:
        return True
    if arr[i] > arr[i+1]:
        return False
    return is_sorted(arr, i + 1)

nums = [1, 2, 3, 4, 5]
print(is_sorted(nums))