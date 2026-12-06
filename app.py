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


def add_member():
    name = input("Member name: ")
    phone = input("Phone: ")
    cursor.execute(
        "INSERT INTO members (name, phone) VALUES (%s, %s)",
        (name, phone)
    )
    conn.commit()
    print("Member added")


def view_members():
    cursor.execute("SELECT * FROM members")
    for row in cursor.fetchall():
        print(row)


def issue_book():
    book_id = int(input("Book ID: "))
    member_id = int(input("Member ID: "))

    cursor.execute(
        "SELECT available FROM books WHERE book_id = %s", (book_id,)
    )
    book = cursor.fetchone()
    if book is None:
        print("Book not found")
        return
    if book[0] == 0:
        print("Book is not available")
        return

    cursor.execute(
        "SELECT member_id FROM members WHERE member_id = %s", (member_id,)
    )
    if cursor.fetchone() is None:
        print("Member not found")
        return

    cursor.execute(
        "INSERT INTO issued_books (book_id, member_id, issue_date) "
        "VALUES (%s, %s, CURDATE())",
        (book_id, member_id)
    )
    cursor.execute(
        "UPDATE books SET available = 0 WHERE book_id = %s", (book_id,)
    )
    conn.commit()
    print("Book issued")


def return_book():
    book_id = int(input("Book ID: "))

    cursor.execute(
        "SELECT issue_id FROM issued_books "
        "WHERE book_id = %s AND return_date IS NULL",
        (book_id,)
    )
    issue = cursor.fetchone()
    if issue is None:
        print("This book is not issued")
        return

    cursor.execute(
        "UPDATE issued_books SET return_date = CURDATE() "
        "WHERE issue_id = %s",
        (issue[0],)
    )
    cursor.execute(
        "UPDATE books SET available = 1 WHERE book_id = %s", (book_id,)
    )
    conn.commit()
    print("Book returned")


def view_issued():
    cursor.execute(
        "SELECT issued_books.issue_id, books.title, members.name, "
        "issued_books.issue_date, issued_books.return_date "
        "FROM issued_books "
        "JOIN books ON issued_books.book_id = books.book_id "
        "JOIN members ON issued_books.member_id = members.member_id"
    )
    for row in cursor.fetchall():
        print(row)


while True:
    print("\n1. Add book")
    print("2. View books")
    print("3. Add member")
    print("4. View members")
    print("5. Issue book")
    print("6. View issued books")
    print("7. Return book")
    print("8. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        add_member()
    elif choice == "4":
        view_members()
    elif choice == "5":
        issue_book()
    elif choice == "6":
        view_issued()
    elif choice == "7":
        return_book()
    elif choice == "8":
        break
    else:
        print("Invalid choice")

conn.close()