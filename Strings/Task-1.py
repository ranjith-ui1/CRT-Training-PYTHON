#Task: create a string with yours frnds names

name = "anand"

#split the names to in a list
#join the string "-"
#Traverse over the name sring and find the index
#of the person name starting with "A"
#print the person name
#count the len of the name & check "a" occurances
#print the frnd name with 30 spaces in center

#frnds = "Anand, chetan, bharath "
#print(frnds.split())
#separated = frnds.split()
#print(type(separated))

#new = "-".join(separated)
#print(new)

frnds = "anand"
print(frnds.index("a"))

name = "anand,chetan,bharath"

for frnds in range(len(name)):
    print(name[frnds])
    if name == frnds:
        print()

print(f"My name is {name}")


print(name.count("a"))


print(name.center(30))

