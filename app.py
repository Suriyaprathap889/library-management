import mysql.connector
import getpass

pwd = getpass.getpass("MySQL password: ")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password=pwd,
    database="library_db",
    use_pure=True
)
cursor = conn.cursor()


def add_book():
    title = input("Book title: ")
    author = input("Author: ")
    cursor.execute(
        "INSERT INTO books (title, author) VALUES (%s, %s)",
        (title, author)
    )
    conn.commit()
    print("Book added")


def view_books():
    cursor.execute("SELECT * FROM books")
    for row in cursor.fetchall():
        print(row)


while True:
    print("\n1. Add book")
    print("2. View books")
    print("3. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        break
    else:
        print("Invalid choice")

conn.close()