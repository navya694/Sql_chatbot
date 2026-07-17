import mysql.connector

def get_schema():

    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Navya@2004",
        database="Northwind_Dataset"
    )

    cursor = conn.cursor()

    cursor.execute("SHOW TABLES")

    tables = cursor.fetchall()

    schema = {}

    for table in tables:

        table_name = table[0]

        cursor.execute(f"SHOW COLUMNS FROM {table_name}")

        columns = cursor.fetchall()

        schema[table_name] = [col[0] for col in columns]

    conn.close()

    return schema 