'''
sms ---> click on this link
to get 100 rs

if sms has "click on link":
    print("spam")

    win money 200000 by playing games

100 percent placements get the opportunity

nested if or elif to check if suspicious msgs are available
spam msg


money = input():

if "win money" in message:
    print("spam message")

'''

#Taking the message from the user
message = input("Enter the message: ")

#conversion of message to lower
message = message.lower()


#spam -- detection

if "win money" in message:
    print("spam message detected")
elif "free offer" in message:
    print("spam message detected")
elif "click this" in message:
    print("spam message detected")
else:
    print("No spam")


'''
a = 10
b = 10
a is b ---? True/False

is ---> Identity

a in b ? ---? False

in --->  checks for the value

a = [1,2,3]
b = [1,2,3]
c = a

is ---> Identity(Memory location)

a is b ? --False
a in b ? ---?False

a ---> [1,2,3] False

l in b ? True

Identity : is , is not
membership operators : in and not in


a is c --->True


'''