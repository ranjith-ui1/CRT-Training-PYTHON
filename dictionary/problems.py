'''
text = "apple banana pineapple strawberry banana apple"
#Find the frequency of the words?
words = text.split()
freq = {}
for word in words:
    if word in freq:
      freq[word] +=1
    else:
      freq[word] = 1
print(freq)

#output:{'apple':2,'banana':2,'pineapple':1,'strawberry':1}
'''
'''
#shallow copy
student = {
    "Name":"Manish",
    "RollNo":8
}
b = student.copy()                 #present values copy
print(b)

student["RollNo"] = 9
print(student)

print(b)

c = student                                  #assignment assign
print(c)

student["RollNo"] = 10
print(c)

#Why dict is faster?

#Hashing -- dict stores data in hashtable
#Time complexity:O(1)
#Searching --> O(1)
#insert,deleting --> O(1)

data = {
    "a":1,
    "a":2
}
print(data)
'''
'''
#Create a dict with employee details
#now add branch and phone num at a time
#fetch all the key and value using loop
#make sure to copy before deleting any pair
#pop the last added pair
#print the pairs without deleting


#addon: make the employee a nested dict
#with multiple employees
#each employee has task with arr=[1,2,3] 
#now print key values using looping
employee = {
    "Name":"Chetan",
    "Age":30,
    "company":"Tcs"
    }
print(employee)

employee.update({"Branch":"CSE","phone":"9701234567"})
print(employee)

for key,value in employee.items():
    print(key,value)

employee["Branch"] = "CSD"
print("Branch")
b = employee.copy()                 #present values copy
print(b)

c = employee                                  #assignment assign
print(c)

employee["Branch"] = "CSH"
print(c)

employee.pop("Branch")
print(employee)

employee = {
    "a":1,
    "b":2
}

print(employee)
'''
'''
# Employee nested dictionary with multiple employees
employees = {
    "emp1": {
        "name": "John",
        "age": 25,
        "task": [1, 2, 3]
    },
    "emp2": {
        "name": "Alice",
        "age": 28,
        "task": [1, 2, 3]
    }
}

# Add branch and phone number one at a time
employees["emp1"]["branch"] = "IT"
employees["emp1"]["phone"] = "9876543210"

employees["emp2"]["branch"] = "HR"
employees["emp2"]["phone"] = "9123456780"

print("Original Dictionary:")
print(employees)

# Copy before deleting any pair
employees_copy = employees.copy()

# Pop the last added pair (phone)
removed_pair = employees["emp1"].popitem()

print("\nPopped Pair from emp1:")
print(removed_pair)

# Print pairs without deleting
print("\nEmployee Details (without deleting):")
for emp_id, details in employees.items():
    print(f"\n{emp_id}")
    for key, value in details.items():
        print(f"{key} : {value}")

# Fetch all keys and values using loops
print("\nAll Keys and Values:")
for emp_id, details in employees.items():
    for key, value in details.items():
        print(key, "->", value)

# Print copied dictionary
print("\nCopied Dictionary (before deletion):")
for emp_id, details in employees_copy.items():
    print(f"\n{emp_id}")
    for key, value in details.items():
        print(f"{key} : {value}")
'''

#problem-2:
#Group anagram:
#input:["eat","tea","tan","ate","nat","bat"]

#output:[[eat,tea,ate],[tan,nat],[bat]]
'''
words = ["eat", "tea", "tan", "ate", "nat", "bat"]

groups = {}

for word in words:
    key = "".join(sorted(word))

    if key not in groups:
        groups[key] = []

    groups[key].append(word)

result = []

for value in groups.values():
    result.append(value)

print(result)
''''''
words = ["eat","tea","tan","ate","nat","bat"]
groups = {}

for word in words:
    key = "".join(sorted(word))

    if key in groups:
        groups[key].append(word)
    else:
        #creates a list
        groups[key] = [word]
print(list(groups.values()))
'''
'''
#problem:3
#Top k frequent elements
#input[1,1,1,2,2,3]
#k = 2
#output [1,2]

nums = [1, 1, 1, 2, 2, 3]
k = 2

freq = {}

# Count frequencies
for num in nums:
    if num in freq:
        freq[num] = freq[num] + 1
    else:
        freq[num] = 1

result = []

for _ in range(k):
    max_count = 0
    max_num = None

    for num in freq:
        if freq[num] > max_count:
            max_count = freq[num]
            max_num = num

    result.append(max_num)
    freq[max_num] = 0   # Mark as used

print(result)
'''
'''
nums = [1, 1, 1, 2, 2, 3]
k = 2

freq = {}

for i in nums:
    if i in freq:
        freq[i] += 1

    else:
        freq[i] = 1

#sort by the frequence desecnding
result = sorted(freq, key=freq.get,reverse = True)

print(result[:k])
'''