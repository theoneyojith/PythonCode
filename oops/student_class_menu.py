class student:
    def __init__(self, name, rollno, marks):
        self.name = name
        self.rollno = rollno
        self.marks = marks

    def displayyyy(self):
        print("Name:", self.name)
        print("Roll number:", self.rollno)
        print("Marks:", self.marks)


class studentManagementSystem:
    def __init__(self):
        self.studentlist = []

    def add_Student(self, name, roll_no, marks):
        s = student(name, roll_no, marks)
        self.studentlist.append(s)
        print("Student added successfully!")

    def display_student(self):
        for s in self.studentlist:
            s.displayyyy()

    def find_student(self, rollno):
        for s in self.studentlist:
            if s.rollno == rollno:
                s.displayyyy()
                return
        print("Student not found")

    def delete_student(self, rollno):
        for s in self.studentlist:
            if s.rollno == rollno:
                self.studentlist.remove(s)
                print("Student deleted successfully!")
                return
        print("Student not found")


def main():
    system = studentManagementSystem()

    while True:
        print("\n....Student Management System.....")
        print("1.Add student")
        print("2.Find student")
        print("3.Delete student")
        print("4.Display all students")
        print("5.Exit")

        choice = int(input("Enter your choice="))

        if choice == 1:
            name = input("Enter student name:")
            rollno = int(input("Enter roll no:"))
            marks = float(input("Enter marks:"))

            system.add_Student(name, rollno, marks)

        elif choice == 2:
            rollno = int(input("Enter roll no to find:"))
            system.find_student(rollno)

        elif choice == 3:
            rollno = int(input("Enter roll no to delete:"))
            system.delete_student(rollno)

        elif choice == 4:
            system.display_student()

        elif choice == 5:
            print("EXITING PROGRAM...")
            break

        else:
            print("Invalid choice! Try again")


if __name__ == "__main__":
    main()