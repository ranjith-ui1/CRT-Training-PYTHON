#water bottle tracker
'''
N = int(input("no of glassess consumed each hour: "))
arr = []
#for i in range(0,N):
'''
#1.no of hours
#2.water intake

#read the number of hours
n = int(input())

#Read the glasses consumed
glasses  = list(map(int,input().split()))
#list -->[100,200]
#input -->user(string)
#split -->"100200"-->"100","200"
#int  --> 100,200



#store total water intake
total = 0

hours = 0

#loop through each glass of water
for glass in glasses:
    #add  water intake
    total = total + glass

    #Increase the hours count

    hours = hours + 1

    if total >= 8:
        break
print(hours)
print(total)