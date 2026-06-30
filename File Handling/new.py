#read csv
# import csv
# with open("students.csv","r") as file:
#     reader = csv.reader(file)
#     for row in reader:
#         print(row)

# file = open("Image.jpeg","rb")
# data = file.read()
# print(data)

# #Task:2 Count the lines in a file
# lines = len(file.readlines())
# print(lines)


#Task:3 search a word in a file
word = input("Enter the word")
with open("new.txt","r") as file:
    content = file.read()
    for word in content:
        print("word Found")
        break
    else:
        print("No word")