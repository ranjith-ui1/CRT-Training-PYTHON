'''
Problem 3 — Bank Account Management
Problem Statement
Create a class 
BankAccount .
Requirements
▪ 
▪ 
▪ 
▪ 
Use constructor to initialize: 
Create instance methods: 
display_balance()
account_holder , 
deposit(amount) , 
balance
withdraw(amount) , 
Withdrawal should only happen if balance is sufficient.
Print 
"Insufficient Balance" if withdrawal amount exceeds balance.
Example Data
Sample Input:
Amit
10000
2000
5000
Sample Output:
Amount Deposited: 2000
Amount Withdrawn: 5000
Current Balance: 7000
'''
class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print("Amount Deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print("Amount Withdrawn:", amount)
        else:
            print("Insufficient Balance")

    def display_balance(self):
        print("Current Balance:", self.balance)


# Input
account_holder = input()
balance = int(input())
deposit_amount = int(input())
withdraw_amount = int(input())

# Object creation
account = BankAccount(account_holder, balance)

account.deposit(deposit_amount)
account.withdraw(withdraw_amount)
account.display_balance()