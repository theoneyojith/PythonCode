#Banking demo application 
#We have to make this and read comments for how it is executed
#This example is to showcase the use of functions and is in no way a valid menu programming example.
def deposit(balance):
    deposit = int(input("Enter the amount you want to deposit:"))
    balance = balance + deposit
    print("Balance is: ", balance)

def withdraw():
    min_bal = 2000
    balance = 8000
    with_amt = int (input("Enter the amount you want to withdraw: ")) #<<<<<----- Banking application using while loop and if elif else statements ----->>>>>
    if with_amt > balance:                                            #<<<<<----- This type of code is called menu programming and most menu are coded this way ----->>>>>
        print("Insufficient balance.") #These are if else statement inside the is else state
    elif balance - with_amt < min_bal:
        print("You cannot withdraw the amount.")
    else:
        print("Transaction Successful. Your remaining balance is:", balance - with_amt)
    balance = balance - with_amt

 
balance = 8000
while True: # This will loop till break is reached
    try:
        option = int(input("Select the process what you want to do \n 1. Deposit \n 2. Withdraw \n 3. Balance \n 4.Quit \n Enter the choice: "))
   

        if option == 1:
            deposit(balance)  
        elif option == 2:
            withdraw()
    
        elif option == 3:
            print("Remaining balance is: ", balance) 
        elif option == 4:
            print("Thank You for banking with us!")
            break # Used to break the loop
        else:
            print("Please enter option between 1 to 4 only.")
    except ValueError:
            print("Invalid input. Please enter a number.")