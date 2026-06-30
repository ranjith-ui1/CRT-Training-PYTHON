'''
Problem 4 — Product Discount Calculator Using
Static Method
Problem Statement
Create a class 
Product .
Requirements
▪ 
▪ 
Instance variables: 
product_name , 
Create a static method: 
price
calculate_discount(price,
discount_percent)
▪ 
▪ 
Method should return final discounted price.
Create instance method 
Example Data
Sample Input:
Laptop
50000
10
display_product() .
Sample Output:
Product: Laptop
Original Price: 50000
Discounted Price: 45000
'''
class Product:
    def __init__(self, product_name, price):
        self.product_name = product_name
        self.price = price

    @staticmethod
    def calculate_discount(price, discount_percent):
        return price - (price * discount_percent / 100)

    def display_product(self, discounted_price):
        print("Product:", self.product_name)
        print("Original Price:", self.price)
        print("Discounted Price:", int(discounted_price))


# Input
product_name = input()
price = int(input())
discount_percent = int(input())

# Object creation
product = Product(product_name, price)

discounted_price = Product.calculate_discount(price, discount_percent)
product.display_product(discounted_price)