import math
class shape:
    def area (self):
        pass
    def perimeter(self):
        pass

class circle(shape):
    def __init__(self, r):
        self.r = r
    def area(self):
        return math.pi * self.r ** 2
    def perimeter(self):
        return 2 * math.pi * self.r

r = 4
c1 = circle(r)
c_area = round(c1.area(),2)
print("Area of circle: ", c_area)
c_peri = round(c1.perimeter(),2)
print("Perimeter of circle: ", c_peri)