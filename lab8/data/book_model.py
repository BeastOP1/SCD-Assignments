class Book:
    def __init__(self, book_id: str, title: str, is_issued: bool = False):
        self.book_id = book_id
        self.title = title
        self.is_issued = is_issued

