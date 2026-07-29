
import mysql.connector
connection=mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="Movie_booking"
)
print("connected")
cursor=connection.cursor()