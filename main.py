class Book:
    def __init__(self, book_id, title, author, available):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def borrow(self):
        if self.available:
            self.available = False
            return "Book borrowed successfully."
        return "Book is not available."
    
    def return_book(self):
        if not self.available:
            self.available = True
            return "Book returned successfully."
        return "Book was not borrowed."
    
    def details(self):
        availability = "Available" if self.available else "Not Available"
        return f"ID: {self.book_id}, Title: {self.title}, Author: {self.author}, Status: {availability}"

class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
    
    def remove_book(self, book_id):
        for b in self.books:
            if b.book_id == book_id:
                self.books.remove(b)
                return "Book removed successfully."
        return "Book not found."
    
    def search_book(self, book_id):
        for b in self.books:
            if b.book_id == book_id:
                return b
        return "Book not found."

    def view_books(self):
        return [book.details() for book in self.books]


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book):
        if book.borrow() == "Book borrowed successfully.":
            self.borrowed_books.append(book)
            return "You have borrowed the book."
        return "Cannot borrow the book."

    def return_book(self, book):
        if book in self.borrowed_books:
            if book.return_book() == "Book returned successfully.":
                self.borrowed_books.remove(book)
                return "You have returned the book."
        return "Cannot return the book."
    
    def view_borrowed_books(self):
        return [book.details() for book in self.borrowed_books]
    

user = User("Aditya")