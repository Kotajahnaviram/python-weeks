class Person:
    def __init__(self, name, age):
        self.name = name        # public
        self.__age = age        # private

    def get_age(self):          # getter method
        return self.__age

    def set_age(self, new_age): # setter method
        if new_age > 0:
            self.__age = new_age
        else:
            print("Invalid age")
# Create object
p = Person("Alice", 25)

print(p.name)       
print(p.get_age())   

p.set_age(30)       
print(p.get_age())

p.set_age(-5)       
