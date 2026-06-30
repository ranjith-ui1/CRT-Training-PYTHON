'''
Student Record Management:
A college wants to maintain student
records permanently
write a python program to
1.accept student_name and marks
2.store records in a file
named students.txt
3.display all records
4.handle file exceptions properly

try:
    # Accept student details
    name = input("Enter student name: ")
    marks = input("Enter student marks: ")

    # Store record in file
    with open("students.txt", "a") as file:
        file.write(f"{name} - {marks}\n")

    print("Record saved successfully!")

except IOError:
    print("Error while writing to the file.")

try:
    # Display all records
    print("\nStudent Records:")
    with open("students.txt", "r") as file:
        records = file.read()
        print(records)

except FileNotFoundError:
    print("students.txt file not found.")

except IOError:
    print("Error while reading the file.")
'''


class StudentManager:
    def add_student(self):
        try:
            name = input("Name:")
            marks = input("Marks:")
            with open("student.txt","a") as file:
                file.write(name + " "+ marks)
            print("Records added")

        except Exception as e:
            print(e)
    def display_records(self):
            try:
                with open("students.txt","r") as file:
                    content = file.read()
                    print("Students Records:")
                    print(content)
            except FileNotFoundError as e:
                print(e)
obj = StudentManager()
obj.add_student()
obj.display_records()
