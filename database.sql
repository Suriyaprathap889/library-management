CREATE DATABASE library_db;
USE library_db;

CREATE TABLE books (
    book_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    author VARCHAR(50),
    available INT DEFAULT 1
);

CREATE TABLE members (
    member_id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    phone VARCHAR(15)
);

CREATE TABLE issued_books (
    issue_id INT AUTO_INCREMENT PRIMARY KEY,
    book_id INT,
    member_id INT,
    issue_date DATE,
    return_date DATE,
    FOREIGN KEY (book_id) REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

INSERT INTO books (title, author) VALUES ('Python Basics', 'Ravi');
INSERT INTO books (title, author) VALUES ('SQL Guide', 'Kumar');

INSERT INTO members (name, phone) VALUES ('Kumar', '9999999999');
INSERT INTO members (name, phone) VALUES ('Priya', '8888888888');

INSERT INTO issued_books (book_id, member_id, issue_date)
VALUES (1, 1, '2026-12-05');

SELECT books.title, members.name, issued_books.issue_date
FROM issued_books
JOIN books ON issued_books.book_id = books.book_id
JOIN members ON issued_books.member_id = members.member_id;