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
        update_query = "UPDATE employees set LastName = 'Sharma' where FirstName = 'John'"
        cursor.execute(update_query)
        connection.commit()

except Error as e:
    print(f"Error while connecting to MySQL: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()