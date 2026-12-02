
class Student:
    def __init__(self, name, grade, roll_no):
        self.name = name
        self.grade = grade
        self.roll_no = roll_no

    def display_info(self):
        print(f"Name: {self.name}")
        print(f"Grade: {self.grade}")
        print(f"Roll No: {self.roll_no}")

class StudentManagementSystem:
    def __init__(self):
        self.studentsList = []
    def add_student(self, name, grade, roll_no):
        student = Student(name, grade, roll_no)
        self.studentsList.append(student)
        return True
    def display_students(self):
        for student in self.studentsList:
            student.display_info()
    def find_student(self, roll_no):
        for student in self.studentsList:
            if student.roll_no == roll_no:
                return student
        return None

def main():
    system = StudentManagementSystem()

    system.add_student("Yo", 2, 21)
    system.add_student("AK", 4, 23)
    system.find_student(23).display_info()
    #system.display_students()


if __name__ == "__main__":
    main()