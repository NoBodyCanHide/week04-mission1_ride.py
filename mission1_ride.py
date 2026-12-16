# Parent Class Declaration:
class Ride:
    base = 0
    per_km = 0
    total_rides = 0

    def __init__ (self, rider, km):
        self.rider = rider
        self.km = km
        Ride.total_rides += 1

    def fare(self):
        return self.base + self.per_km * self.km

# Child Class Declaration:
    
class Bike(Ride):
    base = 20
    per_km = 12

class CNG(Ride):
    base = 30
    per_km = 18

class Car(Ride):
    base = 60
    per_km = 30

    def __init__(self, rider, km, ac= False):
        super().__init__(rider,km)
        self.ac = ac

    def fare(self):
        total = super().fare()
        if self.ac:
            total += 50
        return total

# Driver Class 
class Driver:
    def __init__(self,name):
       self.name = name
       self.__balance = 0

    @property
    def balance(self):
       return self.__balance

    def complete(self,ride):
       self.__balance += ride.fare() * 80/100

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount Must Be More Than 0")
        elif amount > self.__balance:
            print("No Sufficient Balance")
        else:
            self.__balance -= amount
            print(f"Taka {amount} has been withdrawn from your Account")


# Ride Information Initialization

milon = Driver ("Mr. Milon")

rides = [
    Bike("Rafi", 5),
    CNG("Nila", 10),
    Car("Tanver", 10, ac= True),
    Car("Sumi", 4),
]

# Polymorphism: 
print("-------------------------------------------")
print("Ride Summary:")
total_fare = 0
for r in rides:
    f = r.fare()
    total_fare += f
    print(f"{type(r).__name__}, {r.rider}, {r.km} K.M. -> Taka {f}")
    milon.complete(r)

print(f"\nTotal Fare: Taka {total_fare} | Company Comission Taka: {total_fare * 20/100:g} | ")
print("-------------------------------------------")
print(f"Payment Summary of: {milon.name}")
print(f"\nTotal Balance Amount: Taka {milon.balance} ")
print("Total Rides Count =", Ride.total_rides)

milon.withdraw(500)
print("Balance Amount: Taka ", milon.balance, sep="")
milon.withdraw(300)
milon.withdraw(-50)