#Question- Write a program to Create mini library system
class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available

class LibrarySystem:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, book):
        self.books.remove(book)

    def display_books(self):
        for book in self.books:
            status = "Available" if book.available else "Not Available"
            print(f"ID: {book.book_id}, Title: {book.title}, Author: {book.author}, Status: {status}")