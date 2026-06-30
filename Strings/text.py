'''
strings: one of the most important topic

strings are sequence of characters:
Enclosed --> '' , "", ''''''

                              Mutability
                              /     \
                            Mutable  Immutable
                              |         |
                              change    cant change
strings are immutable

Example:

name = "Aanish kumar"
name[0] = "M" --> error


#Memory space
str = S T R I N G
      0 1 2 3 4 5

#accessing the elements
str[0]
'''

'''
name = "M A N I S H"
       # 0 1 2 3 4 5
print(name)

#print(name[0])

print(name[0:2])
print(len(name))

str = "college"
    #  0123
print (len(str))

'''
'''
#Slicing:

# str[start,end,step]
 
#print(str[0:3])


#str = "C O L L E G E"
     #  0 1 2 3 4 5 6 
    #  -7-6-5-4-3-2-1

#str[-1:-4]
#str[6:3]

#str[-1]     #----> last character

#str[-2]     #----> second last character

#str[10]      #---->

#ommiting start
#str[:3] ---> col

#C O L L E G E
 #0 1 2 3 4 5 6
# C     L     E
#str[3:]  #-->  lege

#step slicing:
#str[0:6:2] # --->CLE

#print(str[0:6:2])

#Reverse your name

#name = "Manish"
# [::-1] --> starts from -1 and goes upto end

#print(name[::-1])
'''
'''
#string traversal:

name = "chalapathi"
#1st way
for i in range(len(name)):
    print(name[i])
#2nd way
for i in name:
    print(i)
'''
#name = "chalapathi" 
#for ch in range(len(name)):
 #   print(ch,name[ch])

#print(name.upper())
#print(name.lower())
#str = python programming
#print(name.title())
#print(name.capitalize())
#print(name.casefold())

#Replace:
#text = "I love programming"
#print(text)

#replaced_text = text.replace("love","Hate")
#print(replaced_text)
#print(text.replace("love","Hate"))

#fruit = "banana"
#Find the frequency of "a"
#print(fruit.count("a"))

#startswith  --> check 's if starting with letter
name = "Manish"
print(name.startswith("M"))

#endsWith
text  = "python"
print(text.endswith("on"))

#split()
text = "Python C Java "
print(text.split())

#use join
#Python-C-Java
separated = text.split()
print(type(separated))

#print("-".join(separated))
new = "-".join(separated)
print(new)

#searching inside the strings
#find() -->
print(new.find("Python")) #index value

#using membership operator
print("Python" in new)     # boolean value

#index()
text = "Python"
print(text.index("t"))

#which is safe find() or index?

#find() is safe to use

#String formatting

name = "vijay"
age = 20
print(f"My name is {name}and is {age}")
#old college
print("Name:",name, "and age is:", age) #old college

#format()

print("Welcome {}". format(name))

#Escaping character or sequence

print("hello \n word")
print("Hello \t Word")
#R-strings (Regex-regular expressions)
path = "c://downloads/photos/pic.jpeg"
path = r"c://downloads/photos/pic.jpeg"
'''
r ---> tells to your interpreter that there no escape 
characters in path

'''
#swapcase()  ---?

text = "pyThon"
print(text.swapcase())

#casefold() ---> stronger lower conversion
text = "PyThon"
print(text.casefold())

#center() ---?
#text = "PyThon"
#print(text.center(40))

#Task: create a string with youus frnds names

name = "Anand chetan bharath"

#split the names to in a list
#join the string "-"
#Traverse over the name sring and find the index
#of the person name starting with "A"
#print the person name
#count the len of the name & check "a" occurances
#print the frnd name with 30 spaces in center

text = "Anand, chetan, bharath "
print(text.split())
separated = text.split()
print(type(separated))

#print("-".join(separated))
new = "-".join(separated)
print(new)

text = "Anand,chetan,bharath"
print(text.index("t"))

#slicing
name = "Ranjith"
print(name[::-1])

#without slicing
#name = str(input("Enter the name:"))
#ch = "htijnaR"
#or ch in range(len(name)-1,-1,-1):
  #  print(name[ch],end="")

#problem-2 palindrome

#"Madam" --> "madam"
'''
n = str(input("Enter the string:"))           #input a word
reverse = ""                                  #reverse the word
for i in range(len(name)-1,-1-1):
    reverse = reverse +i                       #compare original and reversed

    if name == reverse:
        print("palindrome")                    #palindrome
    else:                                      # or
        print("not a palindrome")               #not palindrome
'''
#slicing
original = input("Enter the string")
reversed = original[::-1]

if original == reversed:
    print("palindrome")
else:
    print("Not a palindrome")