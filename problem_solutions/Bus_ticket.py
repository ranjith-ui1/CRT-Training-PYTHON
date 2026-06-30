#Bus ticket
N = int(input("ticket number"))

if(N % 3 == 0 and N % 5 == 0):
    print("lucky ticket" )
else:
    print("unlucky ticket")
    