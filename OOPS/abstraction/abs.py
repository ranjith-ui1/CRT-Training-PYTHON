'''
What is abstraction?
hiding the internal implementation details
showing the essential
features to the user 
                   or
         what operation is done?
         But Not:
         how operation is working internally
-->complexity is hidden from the user

why use abstraction?
1.Reduces the complexity
2.Improves the security
3.Better Maintenance
4.Clearner code
5.Standardization


#Abstraction in python
python supports abs using:
abstract classes
abstract methods

#ABC Module
ABC -- Abstract Base Class

Abstract class
blueprint of a class
cannot create objects directly

#defines basic common structure 

abstract can have:
1.abs methods
2.normal method

#Abs Method
Methods declared but:
   implementation not provided

Child class Must Implement it
Example:
vehicle

->start()

#ABC --> Abstract Base Class

from abc import ABC,abstractmethod

#abstract class
class Vehicle(ABC):
    #Abstract method
    @abstractmethod
    def start(self):
        pass
#v1 = Vehicle()
'''

from abc import ABC,abstractmethod

#abstract class
class Vehicle(ABC):
    #Abstract method
    @abstractmethod
    def start(self):
        pass
class Car(Vehicle):
    def start(self):
        print("Car started")
v = Car()
v.start()

#Example:2


class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
class Dog(Animal):
    def sound(self):
        print("dog barks")
    
d1 = Dog()
d1.sound()


#multiple abstract methods
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def area(self):
        print("Area Formula")

    def perimeter(self):
        print("Perimeter Formula")
R = Rectangle()
R.area()
R.perimeter()

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
    #Normal method
    def sleep(self):
        print("sleeping")
class Dog(Animal):
    def sound(self):
        print("Bark")

d1 = Dog()
d1.sound()
d1.sleep()

#Example
#payment system:
#pay()
class PaymentGateway(ABC):
    @abstractmethod
    def pay(self):
        pass

class Phonepay(PaymentGateway):
    def pay(self):
        print("Paid using phonepay")
class Paytm(PaymentGateway):
    def pay(self):
        print("Paid using Paytm")
pp = Phonepay()
pt = Paytm()
pp.pay()
pt.pay()

#Task:Create an Abstract class PayGateway
#With two abs methods
#1.Pay
#2.refund
#but amount --: param
#create child class implementations
#1.Creditcardpay
#2.UPI Pay

class PayGateway(ABC):
    @abstractmethod
    def pay(self,amount):
        pass
    @abstractmethod
    def refund(self,amount):
        pass
class Creditcardpay(PayGateway):
        def pay(self,amount):
            print(f"Pay {amount} using creditcard")
        def refund(self,amount):
            print(f"refund {amount} using creditcard")
class UPI(PayGateway):
    def pay(self,amount):
            print(f"Pay {amount} using UPT")
    def refund(self,amount):
            print(f"refund {amount} using UPI")
c1 = Creditcardpay()
c2 = UPI()
c1.pay(5000)
c2.refund(6000)

#Example:3
#Create an abstract class Employee 
# with abs methods:
#calculate_salary()

#Create:
#FullTimeEmployee
#PartTimeEmployee

#Rules:fulltimesalary = 50000
#parttimesalary = hours*500

class Employee(ABC):
    @abstractmethod
    def calculate_salary(self,salary):
        pass
class FullTimeEmployee(Employee):
        def calculate_salary(self,salary):
            return 50000
            #print(f"{salary} using Fulltimesalary")
class  PartTimeEmployee(Employee):
        def __init__(self,hour):
             self.hour = hour
        def calculate_salary(self,salary):
             return self.hour*500
             #print(f"{salary} using Parttimesalary")
f = FullTimeEmployee()
p = PartTimeEmployee(40)
print(f.calculate_salary(50000))
print(p.calculate_salary(50000))

#Example
#Food delivery system:
#Create an abstract class Restaurant
#with methods:
#prepare_food()
#delivery_time()

#Create chid classes:
#1.PizzaShop
#2.BurgerShop
#Display:
#food preparation message
#delivery time

class Restaurant(ABC):
    @abstractmethod
    def prepare_food(self):
         pass
    @abstractmethod
    def delivery_time(self):
         pass
class PizzaShop(Restaurant):
    def prepare_food(self):
         print("pizza is ready")
    def delivery_time(self):
         print("Pizza is Ready")
class BurgerShop(Restaurant):
     def prepare_food(self):
         print("Burger is ready")
     def delivery_time(self):
         print("Burger is ready")
ps = PizzaShop()
bs = BurgerShop()
ps.prepare_food()
bs.prepare_food()
ps.delivery_time()
bs.delivery_time()

'''
Ride Booking application
class -> Ride
method:
calculate_fare(distance)
child:
1.BikeRide
2.CarRide
3.AutoRide

Rules:
Bike --> distance*10
car --> distance*20
Auto --> distance*15

'''
class Ride(ABC):
    @abstractmethod
    def calculate_fare(self,distance):
         pass
class BikeRide(Ride):
     def calculate_fare(self,distance):
        return distance*10
class CarRide(Ride):
    def calculate_fare(self,distance):
        return distance*20
class AutoRide(Ride):
     def calculate_fare(self,distance):
        return distance*15
b1 = BikeRide()
c1 = CarRide()
a1 = AutoRide()
print(b1.calculate_fare(100))
print(c1.calculate_fare(200))
print(a1.calculate_fare(300))

#Magic Methods/Dunder Methods
#__double underscores
#Example:  __init__
#          __add__
#Why?
# Operator overloading
# +
# -
# /


#print(10+10) #20
#print("Hello"+"World") #HelloWorld
# + 
class Number:
    def __init__(self,value):
        self.value = value

    def __add__(self,other):
        self.other =  other
        return self.value + other.value

#make your objects work like built in types
n1 = Number(10)
n2 = Number(20)
print(n1+n2)

#stings:
class Student:
    pass

s1 = Student()
print(s1)

#__str__
class Student:
    def __str__(self):
        return "Student Object"
s1 = Student()
print(s1)

#len() method
class Team:
    def __len__(self):
        return 5
t1 = Team()
print(len(t1))

# == __eq__
class Student:
    def __init__(self,marks):
        self.marks = marks
    def __eq__(self,value):
        return self.marks == value.marks
s1 = Student(90)    
s2 = Student(90)    
print(s1  == s2)

#Repr --> offiicial object representation
#debugging
#development
class Student:
    def __repr__(self):
        return "Hello"
s1 = Student()    
  
print(repr(s1))
