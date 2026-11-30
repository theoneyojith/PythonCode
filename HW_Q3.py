def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    elif marks < 50:
        return "F"
    else:
        return "Enter valid marks"

marks = int(input("Enter your marks: "))
print("Your grade is: ", calculate_grade(marks))