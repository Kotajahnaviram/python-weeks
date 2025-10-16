# Parent class
class Vehicle:
    def start(self):
        print("Vehicle started")

    def stop(self):
        print("Vehicle stopped")

# Child class
class Car(Vehicle):
    def drive(self):
        print("Car is driving")

# Create an object of Car
my_car = Car()
my_car.start()   # inherited from Vehicle
my_car.drive()   # own method
my_car.stop()    # inherited from Vehicle