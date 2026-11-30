import math
class circleArea:
    def __init__(self, r):
        self.r = r

    def area(self):
        return math.pi*self.r*self.r

    def perimeter(self):
        return 2*math.pi*r

r = int(input("Enter radius: "))
circle1 = circleArea(r)


print("Circle ka area yeh hai: ", circle1.area())
print("Circle ka perimeter yeh hai: ", circle1.perimeter())