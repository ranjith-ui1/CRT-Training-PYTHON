#Secret Message Decoder
s = input()

freq = {}

for ch in s:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

values = []

for v in freq.values():
    values.append(v)

possible = False

unique = set(values)
if len(unique) == 1:
    possible = True
else:
    for key in freq:
        temp = {}

        for k in freq:
            temp[k] = freq[k]

        temp[key] -= 1

        if temp[key] == 0:
            del temp[key]

        check = set()

        for v in temp.values():
            check.add(v)

        if len(check) <= 1:
            possible = True
            break

if possible:
    print("YES")
else:
    print("NO")