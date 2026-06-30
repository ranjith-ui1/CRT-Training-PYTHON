n = int(input())                            # arr = list (map(int, input().split()))
arr=list(map(int,input().split()))                                 #10 20 30 40 --> #'10','20','30','40'
for i in range(1,n):                                             #[10,20,30,40]
    #i = 1                                   #traverse over the list
                                            #iteration starts from 1(second element)
    if arr[i] > arr[i-1]:                       #for i in range(1,n):
                                            #if arr[i] > arr[i -1]:
        print(arr[i])                                   #print(arr[i],end="")
