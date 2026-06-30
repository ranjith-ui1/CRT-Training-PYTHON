'''
A University wants to  automate student
result processing
The program should accept:
1.marks of 5 subjects
2.raise exception
if
1.marks are negative
2.marks exceed 100
3.non-numeric input
4.calculate average ang grade
rules:
avg >=75 ->distinction
avg >=60 ->first class
avg >=40 ->pass

marks = []

try:
    for i in range(1, 6):
        mark = float(input(f"Enter marks for Subject {i}: "))

        if mark < 0:
            raise ValueError("Marks cannot be negative.")
        if mark > 100:
            raise ValueError("Marks cannot exceed 100.")

        marks.append(mark)

    avg = sum(marks) / 5

    if avg >= 75:
        grade = "Distinction"
    elif avg >= 60:
        grade = "First Class"
    elif avg >= 40:
        grade = "Pass"
    else:
        grade = "Fail"

    print(f"\nAverage Marks: {avg:.2f}")
    print(f"Grade: {grade}")

except ValueError as e:
    print("Error:", e)




class InvalidMarksError(Exception):
    pass
class StudentResults:
    def _init_(self):
        self.marks=[]
    def input_marks(self):
        try:
            for i in range(5):
                mark=int(input(f"enter subject{i+1} marks"))
                if mark<0 or mark>100:
                    raise InvalidMarksError("marks should be between 0 and 100")
                    self.marks.append(mark)
            average=sum(self.marks)/5
            print("Average:",average)
            if average>=75:
                print("Distinction")
            elif average>=60:
                print("First class")
            elif average>=40:
                print("Pass")
            else:
                print("Fail")
        except ValueError:
            print("Only numerics are allowed")
        except InvalidMarksError as e:
            print(e)
obj=StudentResults()
obj.input_marks()
'''


