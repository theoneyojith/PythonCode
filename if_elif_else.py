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