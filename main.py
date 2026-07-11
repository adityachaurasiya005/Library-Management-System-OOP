from models import Book, Library, User

library = Library()
user = User("Aditya")

library.add_book(Book(1, "Python Crash Course", "Eric Matthes"))
library.add_book(Book(2, "Clean Code", "Robert C. Martin"))
library.add_book(Book(3, "Atomic Habits", "James Clear"))

while True:

    print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
    print("1. View Books")
    print("2. Search Book")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. View Borrowed Books")
    print("6. Add Book")
    print("7. Remove Book")
    print("8. Exit")

    choice = input("\nEnter your choice: ").strip()

    match choice:

        case "1":
            print("\n========== BOOK LIST ==========\n")

            if len(library) == 0:
                print("No books available.")
            else:
                for book in library:
                    print(book)
                    print("-" * 40)

        case "2":
            try:
                book_id = int(input("Enter Book ID: "))
                book = library.search_book(book_id)

                if book:
                    print("\nBook Found\n")
                    print(book)
                else:
                    print("Book not found.")

            except ValueError:
                print("Please enter a valid Book ID.")

        case "3":
            try:
                book_id = int(input("Enter Book ID to borrow: "))
                book = library.search_book(book_id)

                if book:
                    if user.borrow(book):
                        print("Book borrowed successfully.")
                    else:
                        print("Book is already borrowed.")
                else:
                    print("Book not found.")

            except ValueError:
                print("Please enter a valid Book ID.")

        case "4":
            try:
                book_id = int(input("Enter Book ID to return: "))
                book = library.search_book(book_id)

                if book:
                    if user.return_book(book):
                        print("Book returned successfully.")
                    else:
                        print("You haven't borrowed this book.")
                else:
                    print("Book not found.")

            except ValueError:
                print("Please enter a valid Book ID.")

        case "5":
            print("\n========== BORROWED BOOKS ==========\n")

            borrowed = user.view_borrowed_books()

            if borrowed:
                for book in borrowed:
                    print(book)
                    print("-" * 40)
            else:
                print("No borrowed books.")

        case "6":
            try:
                book_id = int(input("Enter Book ID: "))
                title = input("Enter Title: ").strip()
                author = input("Enter Author: ").strip()

                if not title or not author:
                    print("Title and Author cannot be empty.")
                    continue

                book = Book(book_id, title, author)

                if library.add_book(book):
                    print("Book added successfully.")
                else:
                    print("Book ID already exists.")

            except ValueError:
                print("Please enter a valid Book ID.")

        case "7":
            try:
                book_id = int(input("Enter Book ID to remove: "))

                if library.remove_book(book_id):
                    print("Book removed successfully.")
                else:
                    print("Book not found.")

            except ValueError:
                print("Please enter a valid Book ID.")

        case "8":
            print("\nThank you for using the Library Management System!")
            break

        case _:
            print("Invalid choice. Please try again.")