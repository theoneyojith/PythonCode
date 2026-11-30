def addition(n1,n2):
    sum = n1+n2
    print(sum)
def substraction(n1,n2):
    sub = n1-n2
    print(sub)
def multiplication(n1,n2):
    mul = n1*n2
    print(mul)
def division(n1,n2):
    div = n1/n2
    print(div)
def temp_conversion(C):
    F = (C*9/5)+32
    return F

def area_of_circle(r, pi=3.14):#passed argument inside the function, default argument bolte hai isko
    area = pi*r*r
    return area

n1 = float(input("Enter first number: "))  
n2 = float(input("Enter second number "))
print("Addition")
addition(n1,n2)
print("Subtraction")
substraction(n1,n2)
print("Mul")
multiplication(n1,n2)
print("Division")
division(n1,n2)

C = float(input("Enter temperature in Celcuis: "))
F = temp_conversion(C)
print(F)
r = float(input("Enter radius of circle: "))
area = area_of_circle(r)
print(f"Area is {area}")