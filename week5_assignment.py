# ===============================
# Assignment 1: Design Your Own Class
# ===============================

# Base class: Device
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        print(f"Device: {self.brand} {self.model}")

# Subclass: Smartphone (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, storage):
        super().__init__(brand, model)  # Call parent constructor
        self.os = os
        self.storage = storage

    # Method specific to Smartphone
    def smartphone_info(self):
        print(f"Smartphone OS: {self.os}, Storage: {self.storage}GB")

# Subclass: Smartwatch (inherits from Device)
class Smartwatch(Device):
    def __init__(self, brand, model, strap_color):
        super().__init__(brand, model)
        self.strap_color = strap_color

    def watch_info(self):
        print(f"Smartwatch Strap Color: {self.strap_color}")

# ===============================
# Activity 2: Polymorphism Challenge
# ===============================

# Base class: Vehicle
class Vehicle:
    def move(self):
        pass  # Placeholder for polymorphic method

# Subclass: Car
class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

# Subclass: Plane
class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

# Subclass: Boat
class Boat(Vehicle):
    def move(self):
        print("Sailing ⛴️")

# ===============================
# Testing the classes
# ===============================

# Testing Assignment 1
phone = Smartphone("Apple", "iPhone 15", "iOS", 256)
watch = Smartwatch("Samsung", "Galaxy Watch 6", "Black")

phone.device_info()
phone.smartphone_info()
watch.device_info()
watch.watch_info()

print("\n--- Polymorphism Challenge ---")
vehicles = [Car(), Plane(), Boat()]
for v in vehicles:
    v.move()  # Each class responds differently
