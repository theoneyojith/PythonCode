# Use of super keyword
class Company:
    def get_company_name(self):
        print("In parent class company")
        return "Google"
class Employee(Company):
    def info(self):
        # Calling the superclass method using super() function
        c_name = super().get_company_name()
        print("Yojith works at ", c_name)

# Creating object of child class
emp = Employee()
emp.info()
emp.get_company_name()