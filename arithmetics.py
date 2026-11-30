a = 10
b = 20
user_input = int(input("Enter a num for the operation You want to perform \n 1 is addition, 2 is subtraction, 3 is multiplication, 4 is division: "))
if user_input == 1:
    print("Addition:", a + b)
elif user_input == 2:
    print("Subtraction:", a - b)
elif user_input == 3:
    print("Multiplication:", a * b)
elif user_input == 4:
    print("Division:", a / b)
else:
    print("Invalid input. Please enter a number between 1 to 4.")
