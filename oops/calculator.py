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

a1 = calculator(17, 4)
a2 = calculator(20, 6)
print("Addition of first 2 nos:", a1.add())
print("Subtraction of first 2 nos:", a1.sub())
print("Multiplication of first 2 nos:", a1.mul())
print("Division of first 2 nos:", a1.div())
print("Addition of second 2 nos:", a2.add())
print("Subtraction of second 2 nos:", a2.sub())
print("Multiplication of second 2 nos:", a2.mul())
print("Division of second 2 nos:", a2.div())