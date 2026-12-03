import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='Localhost',
        user = 'root',
        password = '99119911',
        database = 'employeedb'
    )

    if connection.is_connected():
        cursor = connection.cursor()
        insert_query = """insert into employees (EmployeeID, FirstName, 
                            LastName, Email, Salary, HireDate, Gender,
                            DepartmentID) values (10, 'John', 'Doe',
                            'john.doe@example.com', 50000, '2023-01-01',
                            'M', 1)"""
        cursor.execute(insert_query)
        connection.commit()

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()