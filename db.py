import mysql.connector

def run_query(sql):

    try:

        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Navya@2004",
            database="northwind_dataset"
        )

        cursor = conn.cursor()

        cursor.execute(sql)

        result = cursor.fetchall()

        columns = [i[0] for i in cursor.description]

        conn.close()

        return columns, result

    except Exception as e:

        return [], str(e)