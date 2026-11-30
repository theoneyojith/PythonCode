no=[1,2,3,4,5,6,7,8,9]
small = no[0]
for i in no:
    if small > i:
        small = i
print(small)