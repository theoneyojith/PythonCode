no = [1,2,3,4,5,6,7,8,9,10,11]
odd = 0
even = 0
for i in no:
    if i%2==0:
        even +=1
    else:
        odd +=1

print(f"Total even numbers are {even} and total odd numbers are {odd}")

