class Bank:
    def __init__(self, ac_no, amt):
        self.ac_no = ac_no
        self.bal = bal

    def deposit(self, amount):
        self.bal = bal+amount

    def getBalance(self):
        print("Balance =  ", self.bal)

#input == ac no, amount
ac_no = 1000
bal = 2000
amount = 3000


b1 = Bank(ac_no, bal)
b1.deposit(amount)
b1.getBalance()