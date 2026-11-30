a=10
b=20
c=5
print("the greatest number is", max(a,b,c))
#Lets understand basic functionality also without using max function
print("Now, we do this without using max waala bhau")
if a>b and a>c:
    print(f"{a} is greatest")
elif b>a and b>c:
    print(f"{b} is greatest")
else:
    print(f"{c} is greatest")