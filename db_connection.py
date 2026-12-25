
import mysql.connector
from mysql.connector import Error


# MySQL Database Connection
def get_connection():

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="USER NAME",
            password="PASSWORD",
            database="retail_sales_db",
            port=3306
        )

        if connection.is_connected():
            print("MySQL Database Connected Successfully!")
            return connection

    except Error as e:
        print("Database Connection Failed!")
        print("Error:", e)

    return None


# Test Database Connection
if __name__ == "__main__":

    connection = get_connection()

    if connection is not None:
        print("Database Name: retail_sales_db")
        print("Connection Status: Connected")

        connection.close()
        print("Database Connection Closed.")
    else:
        print("Please Check Your MySQL Settings.")
