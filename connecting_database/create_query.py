import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host = 'Localhost',
        user = 'root',
        password = '99119911'
    )
    if connection.is_connected():
        '''
        cursor = connection.cursor()
        create_database = "CREATE database test"
        use_db = "USE test"
        create_table = "CREATE table testing (Name varchar(10) not null, Age int not null)"
        cursor.execute(create_database)     # <<<<-----All queries are executed and committed together, not a recommended practice----->>>>>
        cursor.execute(use_db)
        cursor.execute(create_table)
        connection.commit()
        print("The query has been executed successfully.")'''

        '''
        cursor = connection.cursor()
        use_db = "USE test"
        drop_table = "drop table testing"           # <<<<<----- table is dropped ----->>>>>
        cursor.execute(use_db)
        cursor.execute(drop_table)
        connection.commit()
        print("table is dropped")'''

        cursor = connection.cursor()
        use_db = "USE test"
        drop_db = "DROP database test"
        cursor.execute(use_db)
        cursor.execute(drop_db)
        connection.commit()
        print("Database is dropped")

except Error as e:
    print(f"Error occured : {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection has been closed successfully.")