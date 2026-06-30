'''
Loop control:

Break: It stops the Execution of the loop immediately
(Terminates the loop immediately)

continue: skips the current iteration

pass: do's nothing

'''
'''
#Example: Break
i = 1
while i<=10:
    if i == 5:
        break #Terminates at 5

    print(i)
    i += 1
'''
'''
#continue: skips the current iteration and move forward

for i in range(1,11):
    if i == 5:
        continue
    print(i)
'''
'''
#pass: do's nothing (provides the placeholder for code)

for i in range(1,11):
    pass
'''

#write addition of even  numbers
i = 2

while i <= 20:
 if i == 4:
  break
 print(i)
 i += 2 
else: 
  ("above 20" )
  
  
for i in range(1,21):
    if i == 6:
     continue
    print(i)

for i in range(2,21):
  pass

