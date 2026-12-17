# Library Management System
# Bonus Part

# Create Book class
class Book:

    # Constructor
    def init(self, title, author):
        self.title = title
        self.author = author
        self.__is_borrowed = False

    # Display book information
    def display_info(self):
        print("\nBook Information")
        print("----------------")
        print("Title:", self.title)
        print("Author:", self.author)

        if self.__is_borrowed:
            print("Status: Borrowed")
        else:
            print("Status: Available")

    # Borrow book
    def borrow_book(self):
        if self.__is_borrowed:
            print(self.title, "is already borrowed!")
        else:
            self.__is_borrowed = True
            print(self.title, "has been borrowed!")

    # Return book
    def return_book(self):
        if self.__is_borrowed:
            self.__is_borrowed = False
            print(self.title, "has been returned!")
        else:
            print(self.title, "has not been borrowed!")

    # Encapsulation
    @property
    def is_borrowed(self):
        return self.__is_borrowed


# Create Library class
class Library:

    # Constructor
    def init(self):
        self.books = []

    # Add books to library
    def add_book(self, book):
        self.books.append(book)
        print(book.title, "has been added to the library.")

    # Display available books
    def display_available_books(self):
        print("\nAvailable Books")
        print("----------------")

        for book in self.books:
            if not book.is_borrowed:
                print(book.title, "-", book.author)

    # Search book by title
    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                print("\nBook Found!")
                book.display_info()
                return

        print("\nBook not found!")


# Create three book objects
book1 = Book("Python Basics", "John Smith")
book2 = Book("C++ Programming", "David Lee")
book3 = Book("Java Programming", "Mary Brown")


# Create Library object
library = Library()

# Add books to library
print("\nAdding Books...")
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)


# Display book information
book1.display_info()


# Borrow book
print("\nBorrowing book...")
book1.borrow_book()


# Try borrowing the same book again
book1.borrow_book()


# Return book
print("\nReturning book...")
book1.return_book()


# Try returning the book again
book1.return_book()


# Display all available books
library.display_available_books()


# Search book by title
library.search_book("C++ Programming")