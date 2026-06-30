import re

s = input()

numbers = re.findall(r'\d+', s)

max_num = -1

for num in numbers:
    if '9' not in num:
        max_num = max(max_num, int(num))

print(max_num)