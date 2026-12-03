import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='Localhost',
        user = 'root',
        password = '99119911',
        database = 'd1'
    )

    if connection.is_connected():
        #inserted single record in course table
        '''cursor = connection.cursor()
        insert_query = """INSERT INTO courses(course_id, course_name, credits) 
                        VALUES (%s, %s, %s)"""
        values = ("16", "Comedy", "3")
        cursor.execute(insert_query, values)
        connection.commit()
        print("Data inserted into course table successfully.")'''

        #inserted multiple records in course table
        '''cursor = connection.cursor()
        multiple_insert_query = """INSERT INTO courses(course_id, course_name, credits)
                                VALUES (%s, %s, %s)"""
        values = [
            ("17", "Drama", "4"),
            ("18", "Action", "3"),
            ("19", "Romance", "2")
        ]
        cursor.executemany(multiple_insert_query, values)
        connection.commit()
        print("Multiple records inserted into course table successfully.")'''

        #updating a record in course table
        '''cursor = connection.cursor()
        update_query = "UPDATE courses SET course_name = 'Thriller' WHERE course_id = '16'"
        cursor.execute(update_query)
        connection.commit()
        print("Record updated in course table successfully.")'''

        #deleting a record in course table
        '''cursor = connection.cursor()
        delete_query = "DELETE FROM courses WHERE course_id = '19'"
        cursor.execute(delete_query)
        connection.commit()
        print("Record deleted from course table successfully.")'''

        #fetching all records from course table
        '''cursor = connection.cursor()
        cursor.execute("SELECT * FROM courses")
        myresult = cursor.fetchall()
        for data in myresult:
            print(data)'''

        #orderby 
        cursor = connection.cursor()
        query = "SELECT * from courses order by course_name"
        cursor.execute(query)
        myresult = cursor.fetchall()
        for data in myresult:
            print (data)
        print("Used orderby to fetch the sorted data")

except Error as E:
    print(f"Error while connecting to MySQL: {E}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection is closed")