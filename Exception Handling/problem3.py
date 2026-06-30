'''
A company wants to create a file analyzer tools
the program should accept:
1.Accept filename from user
handle:
1.file not found
2.permission
3.empty file
Display
number of lines: len(file.splitlines())
number of words: len(file.split)
number of characters: len(file)
'''
'''
name = input("Enter filename: ")

try:
    f = open(name, "r")
    data = f.read()
    f.close()
    
    if data == "":
        print("File is empty")
    else:
        lines = data.count("\n") + 1
        words = len(data.split())
        chars = len(data)
        
        print("Lines:", lines)
        print("Words:", words) 
        print("Characters:", chars)

except FileNotFoundError:
    print("Error: File not found")
except PermissionError:
    print("Error: Permission denied")
'''

class EmptyFileError:
    pass
class FileAnalyzer:
    def analyze(self,filename):
        try:
            file = open(filename)
            content = file.read()

            if content.strip() == "":
                raise EmptyFileError("File is empty")
            lines = len(content.splitlines())
            words = len(content.split())
            characters = len(content)
            #display the output
            print("Lines:",lines)
            print("Words:",words)
            print("Characters:",characters)
            file.close()
        except FileNotFoundError as e:
            print(e)
        except PermissionError as e:
            print(e)
        except EmptyFileError as e:
            print(e)
        finally:
            print("analysis completed")
filename = input("Enter the filename")
obj = FileAnalyzer()
obj.analyze(filename)