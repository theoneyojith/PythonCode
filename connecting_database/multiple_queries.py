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
        inserty_query = """INSERT INTO departments (DepartmentID, DepartmentName, Location)
                        VALUES (%s, %s, %s)"""
        values = [
            ("8", "ulalala", "Mumbai"),
            ("9", "bimla", "Bangalore"),
            ("10", "test", "Chennai")
        ]
        cursor.executemany(inserty_query, values)
        connection.commit()

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()