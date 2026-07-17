import mysql.connector

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Navya@2004",
        database="Northwind_Dataset"
    )

    print("Connected Successfully")

except Exception as e:
    print("Error:", e)