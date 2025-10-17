from User import User
from Book import Book

class Library:
    def __init__(self):
        self._books = []
        self._users = []
        self._borrowed_books = {}

    @property
    def borrowed_books(self):
        return self._borrowed_books
    
    @property
    def books(self):
        return self._books
    
    def add_book(self, book: Book):
        pass
    
    def register_user(self, user: User):
        pass
    
    def find_book_by_isbn(self, isbn: str) -> Book:
        pass