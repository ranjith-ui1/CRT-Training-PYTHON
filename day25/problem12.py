s = input()
k = int(input())

result = ""

for ch in s:
    if 'A' <= ch <= 'Z':
        result += chr((ord(ch)-65+k)%26 + 65)
    elif 'a' <= ch <= 'z':
        result += chr((ord(ch)-97+k)%26 + 97)
    else:
        result += ch

print(result)