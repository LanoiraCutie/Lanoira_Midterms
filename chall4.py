import mysql.connector
import sys, time

def mach_print(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()

class Book:
    def __init__(self,title,author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn})"

class Ebook(Book):
    def __init__(self, title, author, isbn, file_format):
        super().__init__(title, author, isbn)
        self.file_format = file_format

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - Format: {self.file_format}"

# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     passwd="Secret",
# )
#
# mycursor = mydb.cursor()

#CREATE DATABASE (Uncomment first then run)
# mycursor.execute("CREATE DATABASE IF NOT EXISTS PyLibrary")

#USE DB
# mycursor.execute("USE PyLibrary;")

#CREATE TABLE (Uncomment second then run)
# mycursor.execute("CREATE TABLE books(id INT AUTO_INCREMENT PRIMARY KEY,"
#                  "title VARCHAR(255) NOT NULL,"
#                  "author VARCHAR(255) NOT NULL,"
#                  "ISBN VARCHAR(255) NOT NULL,"
#                  "file_format VARCHAR(255))")

# Class for Database: Challenge4 separated from Challenge1-3 in order for logic on showing all books.
class DatabaseManager:
    def __init__(self, host, user, password, database):
        self.host = host
        self.user = user
        self.password = password
        self.database = database
        self.mydb = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database,
        )
        self.books = []
        self.cursor = self.mydb.cursor()

    def save_book(self, saved_book):
        try:
            val = (saved_book.title, saved_book.author, saved_book.isbn, saved_book.file_format)
        except AttributeError:
            val = (saved_book.title, saved_book.author, saved_book.isbn, None)
        sql = "INSERT INTO books (title, author, isbn, file_format) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql, val)
        self.mydb.commit()

    def load_books(self):
        sql = "SELECT title, author, isbn, file_format FROM books"
        self.cursor.execute(sql)
        return self.cursor.fetchall()

librarydb = DatabaseManager("localhost", "root", "Secret", "pylibrary")
while True:
    mach_print("Welcome to da library")
    mach_print("""What to do?
    1. Add a book
    2. Check all books
    3. Exit""")
    choice = input("Your choice: ")
    if choice == "1":
        booktitle = input("Enter the title of the book: ")
        bookauthor = input("Enter the author of the book: ")
        bookisbn = input("Enter the ISBN of the book: ")
        bookfile = input("Enter the filename of the book (optional, leave empty if none): ")

        if bookfile.strip() == "":
            book = Book(booktitle,bookauthor,bookisbn)
            mach_print(str(book))
        else:
            book = Ebook(booktitle,bookauthor,bookisbn,bookfile)
            mach_print(str(book))
        while True:
            add = input("\nAdd book? (Y/N): ")
            if add.strip().lower() == "y":
                librarydb.save_book(book)
                mach_print("Book added!")
                time.sleep(1)
                print('\n' * 80)
                break
            elif add.strip().lower() == "n":
                print('\n' * 80)
                break
            else:
                mach_print("\nInvalid input. Please try again.")
                continue
    elif choice == "2":
        seebook = librarydb.load_books()
        mach_print("\nAll books:")
        x = 1
        for books in seebook:
            mach_print(f"{x}. {str(books)}")
            x += 1
        time.sleep(5)
        print('\n' * 80)
    elif choice == "3":
        mach_print("Thank you for using this library. bye")
        break
    else:
        mach_print("\nInvalid input. Please try again.")
        time.sleep(2)
        print('\n' * 80)
        continue