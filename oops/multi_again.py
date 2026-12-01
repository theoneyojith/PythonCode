# parent class 1
class Person:
    def person_info(self, name, age):
        print("Inside Person class")
        print("Name:", name, "Age:", age)

# parent class 2
class Company:
    def company_info(self, company_name, location):
        print("Inside Company Class")
        print("Name: ", company_name, "Location: ", location)

# Child class 
class Employee(Person, Company):
    def Employee_info(self, salary, skill):
        print("Inside Employee Class")
        print("Salary: ", salary, "Skill: ", skill)

# Create object of employee
emp = Employee()

# Calling methods of parent classes
emp.person_info("Yojith", 25)
emp.company_info("Google", "Bangalore")
emp.Employee_info(50000, "Python")