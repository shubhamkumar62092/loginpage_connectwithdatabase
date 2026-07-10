import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shubham@8030",
    database="registration_db"
)

cursor = conn.cursor()