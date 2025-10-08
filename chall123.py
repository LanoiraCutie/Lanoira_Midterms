import sys, time

def mach_print(text):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(0.01)
    print()

if __name__ == "__main__":
    # Book class indicated for Challenge 1.
    class Book:
        def __init__(self,title,author, isbn):
            self.title = title
            self.author = author
            self.isbn = isbn

        def __str__(self):
            return f"{self.title} by {self.author} (ISBN: {self.isbn})"

    # Ebook class, inherited from Ebook, indicated for Challenge 2. file_format is added.
    class Ebook(Book):
        def __init__(self, title, author, isbn, file_format):
            super().__init__(title, author, isbn)
            self.file_format = file_format

        def __str__(self):
            return f"{self.title} by {self.author} (ISBN: {self.isbn}) - Format: {self.file_format}"

    # Library Collection / Iterator indicated for Challenge 3.
    class Library:
        def __init__(self):
            self.books = []

        # add_book adds a Book or Ebook object, it depends on what the user inputs.
        def add_book(self, abook):
            self.books.append(abook)

        def __iter__(self):
            self.i = 0
            return self

        def __next__(self):
            if self.i < len(self.books):
                x = self.books[self.i]
                self.i += 1
                return x
            else:
                raise StopIteration

    # Compilation of Challenges 1-3 here.
    library = Library()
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

            # If the filename IS NOT specified, it shows the __str__ of Challenge 1 (Book)
            if bookfile.strip() == "":
                book = Book(booktitle,bookauthor,bookisbn)
                mach_print("\n(Triggered: Challenge 1)")
                mach_print(str(book))
            # If the filename IS specified, it shows the __str__ of Challenge 2 (Ebook)
            else:
                book = Ebook(booktitle,bookauthor,bookisbn,bookfile)
                mach_print("\n(Triggered: Challenge 2)")
                mach_print(str(book))
            while True:
                add = input("\nAdd book? (Y/N): ")
                if add.strip().lower() == "y":
                    library.add_book(book)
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
        # Iterated Library class triggered when showing all books.
        elif choice == "2":
            seebook = iter(library)
            mach_print("\nAll books:")
            x = 1
            for books in seebook:
                mach_print(f"{x}. {str(books)}")
                x += 1
        elif choice == "3":
            mach_print("Thank you for using this library. bye")
            break
        else:
            mach_print("\nInvalid input. Please try again.")
            time.sleep(2)
            print('\n' * 80)
            continue