# Library Management System
# Bonus Part

# Create Book class
class Book:

    # Constructor
    def __init__(self, title, author):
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
    def __init__(self):
        self.books = []

    # Add books to library
    def add_book(self, book):
        self.books.append(book)
        
    # Display available books
    def display_available_books(self):
        print("\nAvailable Books")
        print("----------------")

        found = False

        for book in self.books:
            if not book.is_borrowed:
                print(book.title, "-", book.author)
                found = True

        if not found:
            print("No available books.")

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
book2 = Book("C++ Programming", "Davis")
book3 = Book("Java Programming", "Eric")


# Create Library object
library = Library()


# Add books to library
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)


# Display available books
library.display_available_books()


# Search book by title
search_title = input("\nEnter book title to search: ")
library.search_book(search_title)
