'''

student_dict = {
    "Roll No": 12,
    "Name": "Alice", #name is key and Alice is value, both together are called key value pair
    "Standard": 10,
    "marks": 90,
    "marks": 100  #This will overwrite the previous value of marks key and it will not give any error, because keys are unique in a dictionary
}
print("Original student dictionary:", student_dict)

roll_no = student_dict["Roll No"] #Accessing the value of Roll No using key
print("Roll No of the student is:", roll_no)

roll_no = student_dict.get("Roll No") #Accessing the value of Roll No using get() method
print("Roll No of the student is:", roll_no)

#adding a new key value pair to the dictionary
student_dict["Age"] = 15
print("Updated student dictionary:", student_dict)

#getting all the keys of the dictionary
keys = student_dict.keys()
print("Keys of the student dictionary:", keys)

#getting all the values of the dictionary
values = student_dict.values()
print("Values of the student dictionary:", values)

'''