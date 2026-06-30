s = input()
words = s.split()
result = []
for word in words:
    rev = ""
    for ch in word:
        rev = ch + rev
    result.append(rev)
print(" ".join(result))