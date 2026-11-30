
no_list = [8,4,8,10,2,96,5]
'''
largest = no_list[0]
for i in no_list:
    if i > largest: #This code does not use max function
        largest = i
print(largest)'''
print(max(no_list))