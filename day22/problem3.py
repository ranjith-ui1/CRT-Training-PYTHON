'''
Create class Employee with:
emp_id
name
skills (list)
Read N employees and store in a list.
Use a set to collect all unique skills.
Find employee with maximum number of skills.
Print employees having "Python" skill.
Remove duplicate skills using:
'''
class Order:
    def __init__(self, customer_name, amount):
        self.customer_name = customer_name
        self.amount = amount

    def calculate_bill(self):
        return self.amount


class Veg(Order):
    def calculate_bill(self):
        return self.amount * 1.05


class NonVeg(Order):
    def calculate_bill(self):
        return self.amount * 1.12


class Dessert(Order):
    def calculate_bill(self):
        return self.amount * 1.18


n = int(input())

orders = []

for _ in range(n):
    order_type, customer_name, amount = input().split()
    amount = float(amount)

    if order_type.lower() == "veg":
        orders.append(Veg(customer_name, amount))
    elif order_type.lower() == "nonveg":
        orders.append(NonVeg(customer_name, amount))
    elif order_type.lower() == "dessert":
        orders.append(Dessert(customer_name, amount))

highest_order = 0
highest_customer = ""

count_above_500 = 0

for order in orders:
    bill = order.calculate_bill()

    print(order.customer_name, "Final Bill =", round(bill, 2))

    if bill > highest_order:
        highest_order = bill
        highest_customer = order.customer_name

    if bill > 500:
        count_above_500 += 1

print("Highest Order:", highest_customer, round(highest_order, 2))
print("Orders Above 500:", count_above_500)