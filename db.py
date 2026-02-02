import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Patiala@123",
        database="restaurant_db",
        auth_plugin='mysql_native_password'  # <-- Add this line
    )
    return conn
