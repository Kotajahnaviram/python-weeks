from abc import ABC, abstractmethod

# Abstract Class
class Animal(ABC):

    @abstractmethod
    def sound(self):
        pass  # No implementation here

# Subclass must implement the abstract method
class Dog(Animal):
    def sound(self):
        print("Bark")
class Cat(Animal):
    def sound(self):
        print("Meow")

# Create objects
d = Dog()
c = Cat()

d.sound()  # Output: Bark
c.sound()  # Output: Meow
