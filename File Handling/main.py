'''
'''
# Files helps store data permanently
# File Handing:
# is a process of
# 1.Creating files
# 2.reading the files
# 3.writing the files
# 4.updating the files
# using python

# why file handling?
# data disappears after the program ends

# with files
# 1.store data perm
# 2.data sharing possible
# 3.reports/logs can be generated

# Types of files?
# Text Files:
# 1. .txt
# 2. .csv
# 3. .py
# 4. .json                            # ---> important in mern Stack

# 2.Binary Files:
# 1.Images
# 2.vidoes
# 3.pdf's

# #Opening the files
# Syntax:
# file = open("Filename","mode")


# #r-will tell to python that 
# #line doesnt have any escaping character
# file = open(r"C:\Users\RANJITH\Desktop\CRT-PROGRAM CITY\File Handling\data.txt","r")
# print(file)

# '''
# File Modes
# Mode     Meaning
# r        Read
# w        write
# a        append
# x        create
# r+       read+write
# w+       write+read
# a+       append+read
# rb       read binary
# wb       write binary


# try:
#     file = open(r"C:\Users\RANJITH\Desktop\CRT-PROGRAM CITY\File Handling\data.txt","r")
#     data = file.read()
#     print(data)
#     file.close()
# except FileNotFoundError as e:
#     print("No file found",e)


# #write mode - w

# file = open(r"C:\Users\RANJITH\Desktop\CRT-PROGRAM CITY\File Handling\data.txt","w")
# file.write("Hello students")
# file.close()

# #Creates file if not exist
# #delete the old and add new content 

# #append - mode

# file = open(r"C:\Users\RANJITH\Desktop\CRT-PROGRAM CITY\File Handling\data.txt","a")
# file.write("\nHow are you?")
# file.write("\nHello AK shark")
# file.close()

# #Create mode - x (Creating a new file only)
# #file = open("newfile.txt","x")
# #Gives FileExistsError if already available

# #Read()
# file = open("newfile.txt","r")
# print(file.read())
# file.close()

# #readline()
# file = open("newfile.txt","r")
# print(file.readline())
# file.close()

# #readlines()->reads multiple lines
# file = open("newfile.txt","r")
# lines = file.readlines()
# print(lines)
# file.close

# #readlines --> converts to list

# #write() --> writes the data to file
# file = open("newfile.txt","w")
# file.write("Ranjith\n")
# file.write("Rahul\n")
# file.close()

# #writelines()->write multiple lines (writes list data)
# names = [
#     "Rahul\n",
#     "Anjali\n",
#     "Rajesh"

# ]
# file = open("newfiles.txt","w")
# file.writelines(names)
# file.close()

# #pointer methods:
# #returns the current cursor position
# #tell()
# file = open("newfiles.txt",'r')
# print(file.tell())
# file.read(5)
# print(file.tell())
# file.close()

# #seek(): Moves the cursor position
# file = open("newfiles.txt","r")
# file.seek(3)
# print(file.read())
# file.close()

# #with open()

# with open("newfiles.txt","r") as file:
#     print(file.read())
# #automatic closing

# #student record system
# name = input("Enter student name: ")
# marks = input("Enter the marks: ")
# with open("newfile.txt","a") as file:
#     file.write(name + ""+ marks + "\n")
# print("Record Saved")

# #list --Employee details
# employees = [
#     "Rahul 500000",
#     "Anjali 60000",
#     "Ranjith 10000"
# ]
# with open("newfile.txt","w") as file:
#     for emp in employees:
#         file.write(emp + "\n")
# print("Report Generated")



# CSV --> Comma separated Values
# used:excel,reports,databases

# Example
# name,age,branch
# Ranjith,22,cse
# manish,21,ds
# rahul,22,cse



# import csv
# with open(
#      "students.csv","w",newline=""
#      ) as file:
#     writer = csv.writer(file)
#     writer.writerow(["Name","Age","Branch"])
#     writer.writerow(["Ranjith",23,"CSE"])
#     writer.writerow(["Sravani",24,"CSE"])

#read csv
# import csv
# with open("students.csv","r") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# #binary file handling
#file = open("Image.jpeg","rb")
#data = file.read()
#print(data)

# #Task1: Count words in a file
# with open("data.txt","r") as file:
#     content = file.read()
#     words = len(content.split())
#     print(words)

# #Task:2 Count the lines in a file
# lines = len(file.readlines())
#print(lines)

#Task:3 search a word in a file
# word = input("Enter the word")
# with open("new.txt","r") as file:
#     content = file.read()
#     for word in content:
#         print("word Found")
#     else:
#         print("No word")

#Task 4:Copy one file to another
with open("newfile.txt", "r") as file:
    content = file.read()

with open("newfiles.txt", "w") as file:
    file.write(content)

print("File copied successfully!")



#Task5:Count characters in a file
with open("newfile.txt", "r") as file:
    content = file.read()
    characters = len(content)

print("Number of characters:", characters)

#Task6: