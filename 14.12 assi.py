# Library Management System
# Assignment Part

# Create Book class
class Book:

    # Constructor
    def init(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    # Display book information
    def display_info(self):
        print("\nBook Information")
        print("----------------")
        print("Title:", self.title)
        print("Author:", self.author)

        if self.is_borrowed:
            print("Status: Borrowed")
        else:
            print("Status: Available")

    # Borrow book
    def borrow_book(self):
        if self.is_borrowed:
            print(self.title, "is already borrowed!")
        else:
            self.is_borrowed = True
            print(self.title, "has been borrowed!")

    # Return book
    def return_book(self):
        if self.is_borrowed:
            self.is_borrowed = False
            print(self.title, "has been returned!")
        else:
            print(self.title, "has not been borrowed!")


# Create three book objects
book1 = Book("Python Basics", "John Smith")
book2 = Book("C++ Programming", "David Lee")
book3 = Book("Java Programming", "Mary Brown")


# Display book information
book1.display_info()

# Borrow book
print("\nBorrowing book...")
book1.borrow_book()

# Display updated status
print("\nStatus:", "Borrowed" if book1.is_borrowed else "Available")

# Return book
print("\nReturning book...")
book1.return_book()

# Display updated status
print("\nStatus:", "Borrowed" if book1.is_borrowed else "Available")