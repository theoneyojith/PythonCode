'''
for x in range(5):# will print 0,1,2,3,4
    print(x)

for x in range(10,20): # will print 10,11,12,13,14,15,16,17,18,19
    print(x)

for x in range(10,21,2): # will print 10,12,14,16,18
    print(x)

#To print the sum of numbers from 10 to 20
sum = 0
for x in range(10,21):
    sum = sum + x
    print(sum) #This prints the sum of numbers in each iteration of the loop. The final sum will be printed after the loop ends.
print("Sum of numbers from 10 to 20 is: ", sum)#This gives sum after the loop finally ends.


for x in range(10,21):
    if x % 2 != 0:
        print(x) #This prints odd numbers from 10 to 20

for x in range(11,21,2):
    print(x) #This prints odd numbers from 10 to 20, easier way to print odd numbers from 10 to 20
''' #remove the ''' to run the code
