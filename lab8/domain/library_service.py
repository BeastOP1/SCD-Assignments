from library_exceptions import BookNotAvailableError, BookNotFoundError



class LibraryService:
    "Domain layer: enforces rules and raises exceptions when contracts fail."

    def __init__(self):
        self._books = {}

    def add_book(self, book: Book) -> None:
        self._books[book.book_id] = book

    def find_book(self, book_id: str):
        return self._books.get(book_id)  # Returns None safely instead of KeyError

    def issue_book(self, book_id: str) -> Book:
        book = self.find_book(book_id)

        # Prevent AttributeError on None by explicitly raising a domain exception
        if book is None:
            raise BookNotFoundError(f"No book found with ID {book_id!r}.")

        if book.is_issued:
            raise BookNotAvailableError(f"Book {book.title!r} is currently unavailable.")

        book.is_issued = True
        return book