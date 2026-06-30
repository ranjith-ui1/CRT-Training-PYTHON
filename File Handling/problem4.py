'''
Login Authentication System
A company wants to store user credentials
Write a program:
1.Register users into users.txt
2.login using username and password
3.validate the credentials from file   #credintials means password and username
4.handle invalid login attempts
'''
class LoginSystem:
    def register(self):
            username = input("Enter the username")
            password = input("Enter the password")
            with open("users.txt","a") as file:
                file.write(
                    username + " " +password+"\n"
                )
                print("Registration Successful")
    def login(self):
        try:
            username = input("Enter the username:")
            password = input("Enter the password:")
            found = False
            with open("users.txt","r") as file:
                for line in file:
                    u,p = line.strip().split()
                    if (username == u and password == p):
                        found = True
                        break
                if found:
                    print("Login Successful")
                else:
                    print("Invalid credintials")
        except FileNotFoundError as e:    
            print(e)
obj = LoginSystem()
obj.register()
obj.login