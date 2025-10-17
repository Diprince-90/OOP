# Base class
class Superhero:
    def __init__(self, name, alias, power_level):
        self.name = name
        self.alias = alias
        self.power_level = power_level

    def introduce(self):
        print(f"I am {self.alias}, also known as {self.name}!")

    def use_power(self):
        print(f"{self.alias} uses their power at level {self.power_level}!")

# Subclass 1
class FlyingHero(Superhero):
    def __init__(self, name, alias, power_level, flight_speed):
        super().__init__(name, alias, power_level)
        self.flight_speed = flight_speed

    def use_power(self):
        print(f"{self.alias} takes off into the sky at {self.flight_speed} km/h!")

# Subclass 2
class Speedster(Superhero):
    def __init__(self, name, alias, power_level, run_speed):
        super().__init__(name, alias, power_level)
        self.run_speed = run_speed

    def use_power(self):
        print(f"{self.alias} runs faster than sound at {self.run_speed} km/h!")

# Example usage
hero1 = FlyingHero("Clark Kent", "Superman", 100, 3000)
hero2 = Speedster("Barry Allen", "Flash", 95, 1200)

hero1.introduce()
hero1.use_power()

hero2.introduce()
hero2.use_power()
# Base class
class Vehicle:
    def move(self):
        print("The vehicle moves.")

# Subclass 1
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass 2
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Subclass 3
class Boat(Vehicle):
    def move(self):
        print("Sailing 🚢")

# Subclass 4
class Bicycle(Vehicle):
    def move(self):
        print("Pedaling 🚴")

# Example usage
vehicles = [Car(), Plane(), Boat(), Bicycle()]

for v in vehicles:
    v.move()