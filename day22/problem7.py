'''
Rates:

Mini → ₹10/km
Sedan → ₹15/km
SUV → ₹20/km
Fare

If distance > 20 km:
(20% surge)

Steps
Store rides in list.
Calculate fare.
Find highest fare.
Calculate total earnings.
'''
class Ride:
    def __init__(self, customer_name, distance):
        self.customer_name = customer_name
        self.distance = distance

    def calculate_fare(self):
        return 0


class Mini(Ride):
    def calculate_fare(self):
        fare = self.distance * 10
        if self.distance > 20:
            fare *= 1.2
        return fare


class Sedan(Ride):
    def calculate_fare(self):
        fare = self.distance * 15
        if self.distance > 20:
            fare *= 1.2
        return fare


class SUV(Ride):
    def calculate_fare(self):
        fare = self.distance * 20
        if self.distance > 20:
            fare *= 1.2
        return fare


n = int(input())

rides = []

for _ in range(n):
    ride_type, customer_name, distance = input().split()
    distance = float(distance)

    if ride_type.lower() == "mini":
        rides.append(Mini(customer_name, distance))

    elif ride_type.lower() == "sedan":
        rides.append(Sedan(customer_name, distance))

    elif ride_type.lower() == "suv":
        rides.append(SUV(customer_name, distance))

total = 0

highest_fare = 0
highest_customer = ""

for ride in rides:
    fare = ride.calculate_fare()

    print(ride.customer_name, "Fare =", round(fare, 2))

    total += fare

    if fare > highest_fare:
        highest_fare = fare
        highest_customer = ride.customer_name

print("Total Earnings:", round(total, 2))
print("Highest Fare Ride:", highest_customer)