#Circular Word Chain
n = int(input())

words = []

for i in range(n):
    words.append(input())

valid = True

seen = set()

for word in words:
    if word in seen:
        valid = False
        break
    seen.add(word)

if valid:
    for i in range(n - 1):
        if words[i][-1].lower() != words[i + 1][0].lower():
            valid = False
            break

if valid:
    print("VALID")
else:
    print("INVALID")