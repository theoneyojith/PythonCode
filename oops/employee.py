class Employee:
    def __init__(self, empID, name, dept, salary):
        self.empID = empID
        self.name = name
        self.dept = dept
        self.salary = salary

    def display(self):
        print("Employee ID:", self.empID)
        print("Name:", self.name)
        print("Department:", self.dept)
        print("Salary:", self.salary)


class EmployeeManagementSystem:
    def __init__(self):
        self.empList = []

    def add(self, empID, name, dept, salary):
        for e in self.empList:
            if e.empID == empID:                    #Checking if employee with same ID already exists
                print("Yeh employee hai")
                return 
        e = Employee(empID, name, dept, salary)     #Creating a new employee object
        self.empList.append(e)
        print("Employee add ho gya!")

    def display(self):
        if not self.empList:
            print("No employees found.")
            return

        
        for e in self.empList:
            e.display()


    def find(self, empID):
        for e in self.empList:
            if e.empID == empID:
                e.display()
                return
            
        print("Employee not found")

    def delete(self, empID):
        for e in self.empList:
            if e.empID == empID:
                self.empList.remove(e)
                print("Employee deleted successfully!")
                return
        print("Employee not found")


def main():

    lol = EmployeeManagementSystem()

    while True:
        print("Employee Management System")
        print("1.Add employee")
        print("2.Find employee")
        print("3.Delete employee")
        print("4.Display all employees")
        print("5.Exit")

        try:


            choice = int(input("Enter your choice:"))

            if choice == 1:
                empID = int(input("Enter employee ID:"))
                name = input("Enter employee name:")
                dept = input("Enter employee department:")
                salary = float(input("Enter employee salary:"))
                lol.add(empID, name, dept, salary)

            elif choice == 2:
                empID = int(input("Enter employee ID to find:"))
                lol.find(empID)

            elif choice == 3:
                empID = int(input("Enter employee ID to delete:"))
                lol.delete(empID)

            elif choice == 4:
                lol.display()

            elif choice == 5:
                print("Exiting program...")
                break

            else:
                print("Invalid choice! Please try again.")

        except ValueError:
            print("Invalid input! Please enter a valid number.")

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()