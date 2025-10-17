class Book:
    def __init__(self, title: str, author: str, isbn: str, is_available: bool = True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = is_available


    def __str__(self):
        pass
    
    def borrow(self, isbn: str):
        pass
    
    def return_book(self, isbn: str):
        pass