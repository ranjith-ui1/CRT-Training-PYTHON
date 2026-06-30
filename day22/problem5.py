'''
Create class Account.
Store:
account_number
holder_name
transactions list
Fraud detection:
'''
class Account:
    def __init__(self, account_number, holder_name, transactions):
        self.account_number = account_number
        self.holder_name = holder_name
        self.transactions = transactions

    def average_transaction(self):
        return sum(self.transactions) / len(self.transactions)

    def total_volume(self):
        return sum(self.transactions)

    def suspicious_transactions(self):
        return [t for t in self.transactions if t > 100000]


n = int(input())

accounts = []

for _ in range(n):
    account_number = input()
    holder_name = input()
    transactions = list(map(int, input().split()))

    accounts.append(Account(account_number, holder_name, transactions))

negative_risk = 0

for acc in accounts:
    suspicious = acc.suspicious_transactions()

    if suspicious:
        print("Fraud Alert:", acc.holder_name, suspicious)

    print("Average Transaction:", acc.holder_name,
          round(acc.average_transaction(), 2))

    if acc.total_volume() < 0:
        negative_risk += 1

highest = max(accounts, key=lambda a: a.total_volume())

print("Negative Balance Risk Accounts:", negative_risk)
print("Highest Transaction Volume:", highest.holder_name)