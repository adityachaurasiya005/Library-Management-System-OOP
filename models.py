class Book:
    def __init__(self, book_id: int, title: str, author: str, available: bool = True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

    def borrow(self) -> bool:
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self) -> bool:
        if not self.available:
            self.available = True
            return True
        return False

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return (
            f"ID: {self.book_id}\n"
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Status: {status}"
        )


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book: Book) -> bool:
        for b in self.books:
            if b.book_id == book.book_id:
                return False
        self.books.append(book)
        return True

    def remove_book(self, book_id: int) -> bool:
        for book in self.books:
            if book.book_id == book_id:
                self.books.remove(book)
                return True
        return False

    def search_book(self, book_id: int):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None

    def view_books(self):
        return self.books

    def __len__(self):
        return len(self.books)

    def __iter__(self):
        return iter(self.books)


class User:
    def __init__(self, name: str):
        self.name = name
        self.borrowed_books = []

    def borrow(self, book: Book) -> bool:
        if book.borrow():
            self.borrowed_books.append(book)
            return True
        return False

    def return_book(self, book: Book) -> bool:
        if book in self.borrowed_books:
            if book.return_book():
                self.borrowed_books.remove(book)
                return True
        return False

    def view_borrowed_books(self):
        return self.borrowed_books

    def __str__(self):
        return f"User: {self.name}"