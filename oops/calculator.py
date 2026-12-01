class calculator:
    def __init__(self, n1, n2):
        self.n1 = n1
        self.n2 = n2
    def add(self):
        return self.n1 + self.n2
    def sub(self):
        return self.n1 - self.n2
    def mul(self):
        return self.n1*self.n2
    def div(self):
        return self.n1/self.n2
l = int(input("Enter first number: "))
m = int(input("Enter second number: "))
n = int(input("Enter third number: "))
o = int(input("Enter fourth number: "))
a1 = calculator(l, m)
a2 = calculator(n, o)
print(f"Addition of {a1.n1} and {a1.n2}: {a1.add()}")
print(f"Subtraction of {a1.n1} and {a1.n2}: {a1.sub()}")
print(f"Multiplication of {a1.n1} and {a1.n2}: {a1.mul()}")
print(f"Division of {a1.n1} and {a1.n2}: {a1.div()}")
print(f"Addition of {a2.n1} and {a2.n2}: {a2.add()}")
print(f"Subtraction of {a2.n1} and {a2.n2}: {a2.sub()}")
print(f"Multiplication of {a2.n1} and {a2.n2}: {a2.mul()}")
print(f"Division of {a2.n1} and {a2.n2}: {a2.div()}")