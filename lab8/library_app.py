from lab8.domain.library_exceptions import BookNotAvailableError, BookNotFoundError
from lab8.data.book_model import Book
from lab8.domain.library_service import LibraryService


def attempt_issue(service: LibraryService, book_id: str) -> None:
    "Interface layer: catches domain exceptions and presents clear messages."
    try:
        issued_book = service.issue_book(book_id)
    except BookNotFoundError as error:
        print(f"[NOT FOUND] {error}")
    except BookNotAvailableError as error:
        print(f"[UNAVAILABLE] Cannot issue book: {error}")
    else:
        print(f"[SUCCESS] Issued '{issued_book.title}' (ID: {issued_book.book_id}).")


def main():
    library = LibraryService()
    library.add_book(Book("B-101", "Code Complete"))
    library.add_book(Book("B-102", "Clean Code", is_issued=True))

    print("=== Library Issue Demonstration ===")
    attempt_issue(library, "B-101")  # 1. Successful issue
    attempt_issue(library, "B-102")  # 2. Already-issued book
    attempt_issue(library, "B-999")  # 3. Unknown book (no AttributeError!)


if __name__ == "__main__":
    main()