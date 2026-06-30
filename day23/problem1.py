class InvalidUsernameError(Exception):
    pass


class UserNotFoundError(Exception):
    pass


class ShortUsernameError(Exception):
    pass


class LoginSystem:
    def __init__(self, users):
        self.users = users

    def login(self, username):
        if not username.isalpha():
            raise InvalidUsernameError(
                "Username must contain only alphabets"
            )

        if len(username) < 4:
            raise ShortUsernameError(
                "Username must be at least 4 characters long"
            )

        valid_users = [user.lower() for user in self.users]

        if username.lower() not in valid_users:
            raise UserNotFoundError(
                "Username not found"
            )

        print("Login Successful")


# Input
n = int(input())
users = [input().strip() for _ in range(n)]
username = input().strip()

# Processing
system = LoginSystem(users)

try:
    system.login(username)
except InvalidUsernameError as e:
    print(f"InvalidUsernameError: {e}")
except UserNotFoundError as e:
    print(f"UserNotFoundError: {e}")
except ShortUsernameError as e:
    print(f"ShortUsernameError: {e}")