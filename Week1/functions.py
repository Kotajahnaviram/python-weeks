#A function is a block of reusable code that perform a specific task

# syntax
# def function-name(parameter1,parameter2)
# result=parameter1,parameter2
# return result

print("Hello")               # Output: Hello
print(len("Python"))    # Output: 6

def greet(name):
    print("Hello,", name)
greet("Janu")                     # Output: Hello, Janu

add = lambda x, y: x + y
print(add(5, 3))  # Output: 8

def factorial(n):
    if n == 1:
        return 1
    return n * factorial(n - 1)

print(factorial(5))  # Output: 120

import math
print(math.sqrt(16))  # Output: 4.0
              
