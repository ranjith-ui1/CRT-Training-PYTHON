#Take the username
username = input("Enter the username:")

#First condition
if username == "admin":
    password = input("Enter the password:")

    #Nested condition
    if password == "1234":
        print("Login Successful")
    else:
        print("Wrong password")

else:
    print("Invalid username")
    