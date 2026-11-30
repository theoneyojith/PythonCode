student_dict = {
    "Name": "Rahul",
    "Age": 20,
    "Branch": "Computer Engineering"
}
print("Complete dictionary: ", student_dict)
def fetch(student_dict, umar):
    age = student_dict.get(umar)
    print("Age is: ", age)
fetch(student_dict, "Age")