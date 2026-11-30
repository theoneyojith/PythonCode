def deco_example(func):
    def wrapper():
        print("Before ")
        func()
        print("After ")
    return wrapper

# Syntax is like greet = decorator(greet).decorator calls other
#functions wrapper(user defined) and call greet
@deco_example
def greet():
    print("Hello, world")

greet()
