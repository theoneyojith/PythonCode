
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        user='root',
        password='99119911',
        database='employeedb'
    )

    if connection.is_connected():
        cursor = connection.cursor()

        '''insert_query = "INSERT INTO employees (EmployeeID,FirstName,LastName,Email,Salary,Gender,DepartmentID) VALUES (211,'Sakshi', 'Pawar','pawarsakshi@gmail.com',50000,'F',1)"
        cursor.execute(insert_query)
        connection.commit()'''

        # adding new row in dept table using values
        '''insert_query = "INSERT INTO departments (DepartmentID, DepartmentName,location) VALUES (%s,%s,%s)"
        values = ("7","CS","Kamothe")
        cursor.execute(insert_query, values)
        connection.commit()'''

        # adding multiple rows in dept table using values
        '''insert_query = "INSERT INTO departments (DepartmentID, DepartmentName,location) VALUES (%s,%s,%s)"
        values = [
            ("8","Social media","Mumbai"),
            ("9","NGO","Kalamboli"),
            ("10","DS", "chennai")]
        cursor.executemany(insert_query, values)
        connection.commit()'''

        # updating a row in dept table using values
        '''update_query = "UPDATE employees SET LastName = 'Shete' WHERE FirstName = 'Sakshi'"
        cursor.execute(update_query)
        connection.commit()'''

        # deleting a row in dept table using values
        '''parent_query = "Delete FROM employee_project WHERE EmployeeID = '1'"
        cursor.execute(parent_query)
        connection.commit()'''

        # fetch all
        '''delete_query = "DELETE FROM employees WHERE FirstName = 'Rahul'"
        cursor.execute(delete_query)
        connection.commit()'''

        # fetch all rows from employees table
        '''cursor.execute("SELECT * FROM departments")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''

        # fetch all rows from employees table where location is chennai
        '''query = "SELECT * FROM departments WHERE Location = 'chennai'"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''

        # order by salary in employees table
        query = "SELECT * FROM employees ORDER BY FirstName"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

        # join query
        query = """SELECT employees.FirstName, employees.LastName,
                          departments.DepartmentName
                   FROM employees
                   INNER JOIN departments
                   ON employees.DepartmentID = departments.DepartmentID"""
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)

except Error as e:
    print("Error while connecting to MySQL", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")
