#Bitwise &
#1 only if both bits are 1
''' 
A   B      A&B
0   0       0
0   1       0
1   1       1
1   0       0

'''
# 8 4 2 1

#5 ---> 0 1 0 1
#3 ---> 0 0 1 1
#& ---> 0 0 0 1 

print(5&3)
print(6&2)
















#Example:
'''   
5 --> 0 1 0 1
3 --> 0 0 1 1
| --> 0 1 1 1
'''

print(5|3)  #7
print(12|4) #12

#Bitwise xOR -->IMP interviews
#sane bits --> 0
#differents bits --> 1
#1 if both bits are differents
'''
A B A^B
0 0  0
0 1  1
1 1  0
1 0  1
'''
'''
6 ---> 0 1 1 0
2 ---> 0 0 1 0
^ ---> 0 1 0 0 ---> 4

'''
print(6^2) #4



#Swap the numbers without using a 3rd variable
input = 5, 3
output = 3, 5