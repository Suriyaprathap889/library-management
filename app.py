import mysql.connector
import getpass

pwd = getpass.getpass("MySQL password: ")

try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password=pwd,
        database="library_db",
        use_pure=True
    )
    print("Connected")

    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books")
    rows = cursor.fetchall()
    print("Rows:", len(rows))

    for row in rows:
        print(row)

    conn.close()

except Exception as e:
    print("Error:", e)