class Dog:
    def sound(self):
        print("Bark")

class Cat:
    def sound(self):
        print("Meow")

# A function that accepts any animal
def make_sound(animal):
    animal.sound()
# Create objects
d = Dog()
c = Cat()

# Call the same function
make_sound(d)   # Output: Bark
make_sound(c)   # Output: Meow