# QUESTION 1:OOP
# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def power_on(self):
        return f"{self.brand} {self.model} is now ON."

# Child Class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage):
        # Call the parent constructor
        super().__init__(brand, model)
        self.storage = storage

    def phone_info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage."


# --- Example Usage ---
phone1 = Smartphone("Apple", "iPhone 15", 256)
phone2 = Smartphone("Samsung", "Galaxy S24", 128)

print(phone1.phone_info())
print(phone1.power_on())

print(phone2.phone_info())
print(phone2.power_on())

# QUESTION 2:Polymorphism
# Base Class
class Vehicle:
    def move(self):
        pass   # Placeholder (will be overridden in child classes)


# Child Classes
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


class Bike(Vehicle):
    def move(self):
        print("Riding 🚴")


# --- Example Usage ---
vehicles = [Car(), Plane(), Boat(), Bike()]

for v in vehicles:
    v.move()
