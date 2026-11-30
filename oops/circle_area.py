class circleArea:
    def __init__(self, r, pi=3.14):
        self.r = r
        self.pi = pi

    def area(self):
        return self.pi*self.r*self.r

circle1 = circleArea(14)

print("Circle ka area yeh hai: ", circle1.area())