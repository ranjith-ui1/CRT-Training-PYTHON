'''
n = int(input())
name = list(map(int,input().split()))
Role = list(map(int,input().split()))
work = list(map,(int,input().split()))
Dict = {}
for i in name:
    for j in Role:
        if j in work:
            count = 0
            count +=1
        else:
            count = 0
            Dict.append(i,count)
            Dict.sort()
    print(Dict)
'''

def productivity_report(activities):
    #dict to store employee task count
    count = {}

    #traverse each activity
    for activity in activities:
        #John:Login --> name = John
        #task = Login
        name,task = activity.split()
        name = name.lower()                         #case sensitive --> name.lower

        #check if employee
        #already exsits in dict
        if name in count:
            count[name] +=1
        else:
            #add a new employee with count 1
            count[name] = 1
        employees = list(count.items())

#sort alphabetically by name
    def sort_by_name(item):
    #(John,2) --> tuple format
    #  0   1
        return item[0]
        employees.sort(key = sort_by_name)

#sort by task count
    def sort_by_count(item):
        return item[1]
        employees.sort(key = sort_by_count,reverse = True)
#input section
n = int(input())
#list to store activities
activities = []
for i in range(n):
    activity = input()

    activities.append(activity)
productivity_report(activities)