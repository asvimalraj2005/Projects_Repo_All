class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Not Available"
        return f"[{self.book_id}] {self.title} by {self.author} - {status}"


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book_id, title, author):
        for book in self.books:
            if book.book_id == book_id:
                print("Book ID already exists!")
                return
        new_book = Book(book_id, title, author)
        self.books.append(new_book)
        print("Book added successfully!")

    def view_books(self):
        if not self.books:
            print("No books in the library.")
            return
        print("\nLibrary Books:")
        for book in self.books:
            print(book)

    def borrow_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available:
                    book.available = False
                    print(f"You have borrowed '{book.title}'")
                    return
                else:
                    print("Book is already borrowed.")
                    return
        print("Book ID not found.")

    def return_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.available:
                    book.available = True
                    print(f"You have returned '{book.title}'")
                    return
                else:
                    print("This book was not borrowed.")
                    return
        print("Book ID not found.")


def menu():
    library = Library()
    while True:
        print("\n=== Library Menu ===")
        print("1. Add Book")
        print("2. View Books")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Exit")

        choice = input("Enter choice (1-5): ")

        if choice == '1':
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            library.add_book(book_id, title, author)
        elif choice == '2':
            library.view_books()
        elif choice == '3':
            book_id = input("Enter Book ID to borrow: ")
            library.borrow_book(book_id)
        elif choice == '4':
            book_id = input("Enter Book ID to return: ")
            library.return_book(book_id)
        elif choice == '5':
            print("Exiting the library system. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    menu()
