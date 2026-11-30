#This example is to showcase the use of exception handling in python.
#ValueError is raised when the input is not a valid number and ZeroDivisionError is raised when the user tries to divide by zero.

try:
    num = int(input("Enter a number: "))
    result = 100/num
    print(result)
except ValueError:
    print("Invalid input. Please enter a valid number.")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed. After dividing any number with zero, the answer tends to infinity.")
except NameError:
    print("NameError: This error occurs when a local or global name is not found. It is raised when a variable is not defined.")
finally:
    print("This block will always execute, regardless of whether an exception occurred or not.")
