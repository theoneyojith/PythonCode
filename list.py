
student_list = ['Alice', 'Bob', 'Charlie', 'David', 'Eva']
'''
print("Original student list:", student_list)
print('3rd student in the list is:', student_list[2]) #Accessing the 3rd student in the list

#Changing element using list
student_list[2] = 'Ram'
print('3rd student in the list is:', student_list[2])
'''

'''
for student in student_list:
    print(student) #Printing all the students in the list
    '''

employee_list = ['John', 'Jane', 'Mike', 'Sara', 'Tom']
for employee in employee_list:  
    print(employee) #Printing all the employees in the list

student_list.append('Frank') #Adding a new student to the list
print("Updated student list:", student_list) #Printing the updated student list

student_list.remove('Bob') #Removing a student from the list
print("Updated student list after removing Bob:", student_list) #Printing the updated student list after removing Bob

del student_list[1] #Deleting a student from the list using index
print("Updated student list after deleting 2nd student:", student_list) #Printing the updated student list after deleting 2nd student