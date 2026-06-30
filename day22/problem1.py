'''
Step 1: Create Base Class Vehicle
Data members:
vehicle_number
owner_name
parking_hours
Method:
calculate_bill() → to be overridden by child classes.

Step 2: Create Derived Classes
Car
Inherits Vehicle
Override calculate_bill()
Bill = parking_hours * 30
Bike
Inherits Vehicle
Override calculate_bill()
Bill = parking_hours * 15
Truck
Inherits Vehicle
Override calculate_bill()
Bill = parking_hours * 50

Step 3: Read Input
Read integer N
Create an empty list vehicles
Repeat N times:
Read:
vehicle type
vehicle number
owner name
parking hours
Create corresponding object (Car, Bike, or Truck)
Store object in vehicles

Step 4: Calculate Bills
Initialize:
total_revenue = 0
highest_bill = 0
highest_vehicle = None
Traverse each vehicle in the list:
Call calculate_bill() (polymorphism)
Print bill details
Add bill to total_revenue
If bill > highest_bill
Update highest_bill
Update highest_vehicle

Step 5: Display Results
Print total revenue
Print vehicle with highest bill
'''

class Vehicle:
    def __init__(self,vehicle_number,owner_name,parking_hours):
        self.vehicle_number = vehicle_number
        self.owner_name = owner_name
        self.parking_hours = parking_hours

    def calculate_bill(self):
        return 0
    
class Car(Vehicle):
    def calculate_bill(self):
        return self.parking_hours*30

class Bike(Vehicle):
    def calculate_bill(self):
        return self.parking_hours*15
    
class Truck(Vehicle):
    def calculate_bill(self):
        return self.parking_hours*50

n = int(input())

vehicles = []

for _ in range(n):
    vehicle_type, vehicle_number, owner_name, parking_hours = input().split()
    parking_hours = int(parking_hours)

    if vehicle_type == "Car":
        vehicles.append(Car(vehicle_number, owner_name, parking_hours))
    elif vehicle_type == "Bike":
        vehicles.append(Bike(vehicle_number, owner_name, parking_hours))
    elif vehicle_type == "Truck":
        vehicles.append(Truck(vehicle_number, owner_name, parking_hours))

total_revenue = 0
highest_bill = 0
highest_vehicle = None

print("Vehicle Bills:")

for vehicle in vehicles:
    bill = vehicle.calculate_bill()

    print(
        f"Vehicle No: {vehicle.vehicle_number}, "
        f"Owner: {vehicle.owner_name}, "
        f"Bill: ₹{bill}"
    )

    total_revenue += bill

    if bill > highest_bill:
        highest_bill = bill
        highest_vehicle = vehicle

print("\nTotal Revenue: ₹", total_revenue)

print(
    f"Highest Bill Vehicle: {highest_vehicle.vehicle_number} "
    f"({highest_vehicle.owner_name}) - ₹{highest_bill} "
)