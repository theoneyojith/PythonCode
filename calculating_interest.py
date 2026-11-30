p = int(input("Enter prinvipal amt: "))
r = int(input("Enter rate of interest: "))
t = int(input("Enter time: "))
def interest(p,r,t):
    i = (p*r*t)/100
    return i
i = interest(p,r,t)
print(i)