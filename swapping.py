a = 10
b = 20
print("a is", a)
print("b is", b)
c = a                   #This swapping uses a temporary variable c to store value before swapping
a = b
b = c
print("a is", a)
print("b is", b)
a,b = b,a
print("Easier one->")   #Yaha pe, pythonic way use hua hai, python is the GOAT for a reason
print ("a is", a)
print("b is", b)