def decorator(func):
    def wrapper():
        print("hi")
        func()
        print("bye")
    return wrapper
@decorator
def janu():
    print("Welcome!")

janu()
