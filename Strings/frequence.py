'''
4.find the frequence of the characters
s = "banana"

target = "a"
frequence = 3


'''
text =input("Enter some text: ")

target =input("Enter the target:")
count = 0
for ch in text:
    if ch == target:
       count = count+1
print(count)
       
