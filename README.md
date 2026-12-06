# Library Management System

A command-line library system built with Python and MySQL.

## Features
- Add and view books
- Add and view members
- Issue a book (checks if the book is available)
- Return a book (updates return date and availability)
- View issued books using SQL JOIN

## Technologies
- Python
- MySQL
- Git and GitHub

## Database
Tables: books, members, issued_books (with foreign keys)

## How to Run
1. Run database.sql in MySQL Workbench
2. Install the connector: pip install mysql-connector-python
3. Run: python app.py
4. Enter your MySQL password when asked