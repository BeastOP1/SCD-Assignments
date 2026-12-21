class BookNotAvailableError(Exception):
    "Raised when attempting to issue a book that is already issued."
    pass


class BookNotFoundError(Exception):
    "Raised when a requested book does not exist in the catalog."
    pass