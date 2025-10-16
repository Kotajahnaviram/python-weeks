class Car:
    def __init__(self, brand, color):
        self.brand = brand
        self.color = color

    def drive(self):
        print(f"{self.color} {self.brand} is driving")

# Create objects
car1 = Car("Toyota", "Red")
car2 = Car("BMW", "Black")

car1.drive()  # Output: Red Toyota is driving
car2.drive()  # Output: Black BMW is driving