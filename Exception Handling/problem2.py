'''
The system should accept:
1.Product stock
2.Payment status
3.delivery address
raise exception if:
1.stock unavaliable
2.payment failed
3.address is empty
if all validation pass:
print("order successfully placed")
'''
class OutOfStockError:
    pass
class PaymentFailedError:
    pass
class InvalidAddressError:
    pass
class Order:
    def __init__(self,stock,payment_status,address):
        self.stock = stock
        self.payment_status = payment_status
        self.address = address
    def place_order(self):
        try:
            if self.stock <=0:
                raise OutOfStockError("Product unavailable")
            if not self.payment_status:
                raise PaymentFailedError("Payment is Failed")
            if  self.address.strip() == "":
                raise InvalidAddressError("Address cannot be empty")
            print("Order placed successfully")
        except OutOfStockError as e:
            print(e)
        except PaymentFailedError as e:
            print(e)
        except InvalidAddressError as e:
            print(e)
stock = int(input("Enter the stock:"))
payment = input("Payment successful (Yes/No):").lower
address = input("Enter Address:")
payment_status = payment == "yes"
obj = Order(
    stock,
    payment_status,
    address
)
obj.place_order()