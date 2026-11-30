def reverse(number):
    reversi = 0
    while number>0:
        d = number%10
        reversi = reversi*10 + d
        number = number//10
    return reversi
number = int(input("Enter a number to reverse: "))
print("Reversed number is: ", reverse(number))