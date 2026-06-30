#classroom clap counter
'''
N = int(input("Enter the total number of performances"))
print(N)
arr = []
for i in range(0,N):
    R = int(input("Enter no of claps: "))
    arr.append(R)

print(arr)
x = 0
for i in arr:
    x = x + i
print("total no of claps: ",x)
print("avg no of claps: ",x/N)
'''
#claps = list(map(int,input().split()))

'''
list --> [10,200]
input --> user(string)
split() --> 10200 -->"10","200"
int --> 10,200
claps = list(map(int,input().split()))


'''