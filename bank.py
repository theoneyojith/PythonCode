balance = 8000
option = int(input("Select the process what you want to do \n 1. Deposit \n 2. Withdraw \n 3. Balance \n Enter the choice: "))
if option == 1:
    deposit = int(input("Enter the amount you want to deposit:"))
    balance = balance + deposit
    print("Balance is: ", balance)
elif option == 2:
    min_bal = 2000
    balance = 8000
    with_amt = int (input("Enter the amount you want to withdraw: "))
    if with_amt > balance:
        print("Insufficient balance.")
    elif balance - with_amt < min_bal:
        print("You cannot withdraw the amount.")
    else:
        print("Transaction Successful. Your remaining balance is:", balance - with_amt)
    balance = balance - with_amt
elif option == 3:
    print("Remaining balance is: ", balance)
else:
    print("Invalid input")