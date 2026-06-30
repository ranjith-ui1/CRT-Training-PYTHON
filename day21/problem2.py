'''
Problem 2 — Online Product Inventory System
Problem Statement
An online shopping company wants to manage product inventories.
Create a base class 
• 
Product with private attributes:
• 
__product_name
__prices → array/list of prices from different sellers
Provide getter methods to access these values.
Create a derived class 
InventoryManager that inherits from 
The derived class must perform the following operations:
1. 
2. 
3. 
4. 
5. 
Product .
Find the minimum price.
Find the maximum price.
Count how many prices are greater than or equal to 1000.
Convert the product name to uppercase.
Check whether the product name is a palindrome (ignoring case).
Implement the following methods:
get_min_price()
get_max_price()
count_expensive_prices()
uppercase_name()
is_palindrome()
Input Format
• 
• 
First line contains product name
Second line contains integer 
N
• 
Third line contains 
Output Format
N space-separated integers representing prices
Print in the following format:
Product: <product_name>
Uppercase: <uppercase_name>
Minimum Price: <min_price>
Maximum Price: <max_price>
Expensive Count: <count>
Palindrome: <True/False>
Constraints
1 <= N <= 100
1 <= prices[i] <= 100000
Sample Input
Level
5
1200 999 4500 800 1500
Sample Output
Product: Level
Uppercase: LEVEL
Minimum Price: 800
Maximum Price: 4500
Expensive Count: 3
Palindrome: True

'''
class Product:
    def __init__(self, product_name, prices):
        self.__product_name = product_name
        self.__prices = prices

    def get_product_name(self):
        return self.__product_name

    def get_prices(self):
        return self.__prices


class InventoryManager(Product):
    def get_min_price(self):
        return min(self.get_prices())

    def get_max_price(self):
        return max(self.get_prices())

    def count_expensive_prices(self):
        count = 0
        for price in self.get_prices():
            if price >= 1000:
                count += 1
        return count

    def uppercase_name(self):
        return self.get_product_name().upper()

    def is_palindrome(self):
        name = self.get_product_name().lower()
        return name == name[::-1]


product_name = input().strip()
n = int(input())
prices = list(map(int, input().split()))

product = InventoryManager(product_name, prices)

print("Product:", product.get_product_name())
print("Uppercase:", product.uppercase_name())
print("Minimum Price:", product.get_min_price())
print("Maximum Price:", product.get_max_price())
print("Expensive Count:", product.count_expensive_prices())
print("Palindrome:", product.is_palindrome())