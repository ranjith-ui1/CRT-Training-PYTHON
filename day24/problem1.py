class Student:
    def _init_(self, name, marks):
        self.name = name
        self.marks = marks

    def is_pass(self):
        return self.marks >= 40


passed_count = 0

try:
    with open("students.txt", "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            try:
                name, marks = line.split(",")
                marks = int(marks)

                student = Student(name, marks)

                if student.is_pass():
                    passed_count += 1

            except ValueError:
                # Ignore invalid marks
                continue

    print(passed_count)

except FileNotFoundError:
    print("File Not Found")