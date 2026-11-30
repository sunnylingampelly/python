"""
Day 21 - Project 3: Library Management System (reference solution)
===================================================================
Build your OWN version first (see notes.md). Only then read this file.

Features
- Books, members and loans as dataclasses
- Borrow / return with due dates and late fines
- Search by title, author or ISBN
- Custom exceptions for every business rule
- Data saved to library_data.json (next to this file) and loaded on start
- Menu-driven command line interface with input validation

Run:  python library_system.py
The first run creates library_data.json with a few sample books and members.
Delete that file at any time to start again with the sample data.
"""

from __future__ import annotations

import json
import logging
from dataclasses import dataclass, field, asdict
from datetime import date, timedelta
from pathlib import Path

# ------------------------------------------------------------------
# Settings
# ------------------------------------------------------------------
DATA_FILE = Path(__file__).parent / "library_data.json"
LOAN_DAYS = 14          # how long a member may keep a book
FINE_PER_DAY = 0.50     # fine in EUR for each late day
MAX_LOANS = 3           # max books one member can have at the same time

logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")
log = logging.getLogger("library")


# ------------------------------------------------------------------
# Custom exceptions
# ------------------------------------------------------------------
class LibraryError(Exception):
    """Base class for all library problems. Catch this to catch them all."""


class BookNotFoundError(LibraryError):
    pass


class MemberNotFoundError(LibraryError):
    pass


class BookNotAvailableError(LibraryError):
    pass


class BorrowLimitError(LibraryError):
    pass


class DuplicateError(LibraryError):
    pass


class LoanNotFoundError(LibraryError):
    pass


# ------------------------------------------------------------------
# Data classes
# ------------------------------------------------------------------
@dataclass
class Book:
    isbn: str
    title: str
    author: str
    year: int
    total_copies: int = 1
    available_copies: int | None = None   # None -> same as total_copies

    def __post_init__(self):
        if self.total_copies < 1:
            raise ValueError("A book needs at least 1 copy")
        if self.available_copies is None:
            self.available_copies = self.total_copies

    @property
    def is_available(self) -> bool:
        return self.available_copies > 0

    def __str__(self) -> str:
        return (f"[{self.isbn}] {self.title} by {self.author} ({self.year}) "
                f"- {self.available_copies}/{self.total_copies} available")


@dataclass
class Member:
    member_id: str
    name: str
    fines_paid: float = 0.0

    def __str__(self) -> str:
        return f"[{self.member_id}] {self.name}"


@dataclass
class Loan:
    isbn: str
    member_id: str
    borrow_date: date
    due_date: date
    return_date: date | None = None
    fine: float = 0.0

    @property
    def is_active(self) -> bool:
        return self.return_date is None

    def days_late(self, today: date) -> int:
        end = self.return_date or today
        return max(0, (end - self.due_date).days)

    def to_dict(self) -> dict:
        data = asdict(self)
        # dates are not JSON-friendly -> store as "YYYY-MM-DD" strings
        for key in ("borrow_date", "due_date", "return_date"):
            if data[key] is not None:
                data[key] = data[key].isoformat()
        return data

    @classmethod
    def from_dict(cls, data: dict) -> Loan:
        return cls(
            isbn=data["isbn"],
            member_id=data["member_id"],
            borrow_date=date.fromisoformat(data["borrow_date"]),
            due_date=date.fromisoformat(data["due_date"]),
            return_date=date.fromisoformat(data["return_date"]) if data["return_date"] else None,
            fine=data.get("fine", 0.0),
        )


# ------------------------------------------------------------------
# The Library: holds everything and enforces the rules
# ------------------------------------------------------------------
class Library:
    def __init__(self, name: str = "City Library"):
        self.name = name
        self.books: dict[str, Book] = {}
        self.members: dict[str, Member] = {}
        self.loans: list[Loan] = []

    # ---------- books ----------
    def add_book(self, book: Book) -> None:
        if book.isbn in self.books:
            raise DuplicateError(f"A book with ISBN {book.isbn} already exists")
        self.books[book.isbn] = book

    def get_book(self, isbn: str) -> Book:
        try:
            return self.books[isbn]
        except KeyError:
            raise BookNotFoundError(f"No book with ISBN {isbn!r}") from None

    def remove_book(self, isbn: str) -> Book:
        book = self.get_book(isbn)
        if book.available_copies < book.total_copies:
            raise LibraryError("Cannot remove a book while copies are on loan")
        return self.books.pop(isbn)

    def search(self, text: str) -> list[Book]:
        text = text.lower().strip()
        return [b for b in self.books.values()
                if text in b.title.lower() or text in b.author.lower() or text == b.isbn.lower()]

    # ---------- members ----------
    def register_member(self, name: str) -> Member:
        name = name.strip()
        if not name:
            raise ValueError("Name cannot be empty")
        new_id = f"M{len(self.members) + 1:03d}"
        while new_id in self.members:          # in case some ids were added manually
            new_id = f"M{int(new_id[1:]) + 1:03d}"
        member = Member(new_id, name)
        self.members[new_id] = member
        return member

    def get_member(self, member_id: str) -> Member:
        try:
            return self.members[member_id.upper()]
        except KeyError:
            raise MemberNotFoundError(f"No member with id {member_id!r}") from None

    def active_loans_for(self, member_id: str) -> list[Loan]:
        return [ln for ln in self.loans if ln.member_id == member_id and ln.is_active]

    # ---------- borrowing ----------
    def borrow_book(self, member_id: str, isbn: str, today: date | None = None) -> Loan:
        today = today or date.today()
        member = self.get_member(member_id)
        book = self.get_book(isbn)

        if not book.is_available:
            raise BookNotAvailableError(f"'{book.title}' has no free copies right now")
        active = self.active_loans_for(member.member_id)
        if len(active) >= MAX_LOANS:
            raise BorrowLimitError(f"{member.name} already has {MAX_LOANS} books")
        if any(ln.isbn == isbn for ln in active):
            raise LibraryError(f"{member.name} already has a copy of '{book.title}'")

        book.available_copies -= 1
        loan = Loan(isbn, member.member_id, today, today + timedelta(days=LOAN_DAYS))
        self.loans.append(loan)
        log.info("Loan created: %s", loan)
        return loan

    def return_book(self, member_id: str, isbn: str, today: date | None = None) -> Loan:
        today = today or date.today()
        member = self.get_member(member_id)
        book = self.get_book(isbn)
        for loan in self.active_loans_for(member.member_id):
            if loan.isbn == isbn:
                if today < loan.borrow_date:
                    raise ValueError("Return date cannot be before the borrow date")
                loan.return_date = today
                loan.fine = round(loan.days_late(today) * FINE_PER_DAY, 2)
                member.fines_paid += loan.fine
                book.available_copies += 1
                return loan
        raise LoanNotFoundError(f"{member.name} has not borrowed '{book.title}'")

    def overdue_loans(self, today: date | None = None) -> list[Loan]:
        today = today or date.today()
        return [ln for ln in self.loans if ln.is_active and ln.due_date < today]

    # ---------- statistics ----------
    def stats(self) -> dict:
        return {
            "books": len(self.books),
            "copies": sum(b.total_copies for b in self.books.values()),
            "on_loan": sum(1 for ln in self.loans if ln.is_active),
            "members": len(self.members),
            "fines_collected": round(sum(m.fines_paid for m in self.members.values()), 2),
        }

    # ---------- persistence ----------
    def to_dict(self) -> dict:
        return {
            "name": self.name,
            "books": [asdict(b) for b in self.books.values()],
            "members": [asdict(m) for m in self.members.values()],
            "loans": [ln.to_dict() for ln in self.loans],
        }

    @classmethod
    def from_dict(cls, data: dict) -> Library:
        lib = cls(data.get("name", "City Library"))
        for b in data.get("books", []):
            lib.add_book(Book(**b))
        for m in data.get("members", []):
            member = Member(**m)
            lib.members[member.member_id] = member
        lib.loans = [Loan.from_dict(ln) for ln in data.get("loans", [])]
        return lib

    def save(self, path: Path = DATA_FILE) -> None:
        # write to a temp file first, then replace -> no half-written file on a crash
        tmp = path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")
        tmp.replace(path)

    @classmethod
    def load(cls, path: Path = DATA_FILE) -> Library:
        if not path.exists():
            print("No data file found - starting with sample data.")
            return create_sample_library()
        try:
            data = json.loads(path.read_text(encoding="utf-8-sig"))  # -sig: also OK if a BOM exists
            return cls.from_dict(data)
        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as e:
            log.warning("Could not read %s (%s). Starting with sample data.", path.name, e)
            return create_sample_library()


def create_sample_library() -> Library:
    lib = Library()
    for book in [
        Book("978-0141439518", "Pride and Prejudice", "Jane Austen", 1813, 2),
        Book("978-0451524935", "1984", "George Orwell", 1949, 3),
        Book("978-0547928227", "The Hobbit", "J.R.R. Tolkien", 1937, 1),
        Book("978-0132350884", "Clean Code", "Robert C. Martin", 2008, 1),
        Book("978-1593279288", "Python Crash Course", "Eric Matthes", 2019, 2),
    ]:
        lib.add_book(book)
    lib.register_member("Alice Smith")
    lib.register_member("Bob Jones")
    return lib


# ------------------------------------------------------------------
# Input helpers (all validation in one place)
# ------------------------------------------------------------------
def ask(prompt: str) -> str:
    return input(prompt).strip()


def ask_non_empty(prompt: str) -> str:
    while True:
        value = ask(prompt)
        if value:
            return value
        print("  Please type something.")


def ask_int(prompt: str, minimum: int, maximum: int) -> int:
    while True:
        value = ask(prompt)
        try:
            number = int(value)
        except ValueError:
            print(f"  '{value}' is not a whole number.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"  Please enter a number from {minimum} to {maximum}.")


def ask_date(prompt: str) -> date:
    while True:
        value = ask(prompt)
        if not value:
            return date.today()
        try:
            return date.fromisoformat(value)
        except ValueError:
            print("  Use the format YYYY-MM-DD, or press Enter for today.")


# ------------------------------------------------------------------
# Menu actions
# ------------------------------------------------------------------
def show_books(lib: Library) -> None:
    if not lib.books:
        print("  The library has no books yet.")
    for book in sorted(lib.books.values(), key=lambda b: b.title):
        print("  ", book)


def search_books(lib: Library) -> None:
    results = lib.search(ask_non_empty("Search title/author/ISBN: "))
    if not results:
        print("  Nothing found.")
    for book in results:
        print("  ", book)


def add_book(lib: Library) -> None:
    isbn = ask_non_empty("ISBN: ")
    if isbn in lib.books:                       # fail early, before asking more
        raise DuplicateError(f"A book with ISBN {isbn} already exists")
    title = ask_non_empty("Title: ")
    author = ask_non_empty("Author: ")
    year = ask_int("Year: ", 0, date.today().year)
    copies = ask_int("Number of copies: ", 1, 100)
    lib.add_book(Book(isbn, title, author, year, copies))
    print(f"  Added '{title}'.")


def register_member(lib: Library) -> None:
    member = lib.register_member(ask_non_empty("Member name: "))
    print(f"  Registered {member}. Remember the id: {member.member_id}")


def show_members(lib: Library) -> None:
    if not lib.members:
        print("  No members yet.")
    for m in lib.members.values():
        count = len(lib.active_loans_for(m.member_id))
        print(f"   {m} - {count} book(s) on loan, fines paid: {m.fines_paid:.2f} EUR")


def borrow(lib: Library) -> None:
    member_id = ask_non_empty("Member id (e.g. M001): ")
    isbn = ask_non_empty("Book ISBN: ")
    loan = lib.borrow_book(member_id, isbn)
    print(f"  OK! Due back on {loan.due_date:%a %d %b %Y}.")


def give_back(lib: Library) -> None:
    member_id = ask_non_empty("Member id: ")
    isbn = ask_non_empty("Book ISBN: ")
    when = ask_date("Return date YYYY-MM-DD (Enter = today): ")
    loan = lib.return_book(member_id, isbn, when)
    if loan.fine:
        print(f"  Returned {loan.days_late(when)} day(s) late. Fine: {loan.fine:.2f} EUR")
    else:
        print("  Returned on time. Thank you!")


def show_overdue(lib: Library) -> None:
    overdue = lib.overdue_loans()
    if not overdue:
        print("  No overdue books.")
    today = date.today()
    for ln in overdue:
        book, member = lib.books.get(ln.isbn), lib.members.get(ln.member_id)
        title = book.title if book else ln.isbn
        name = member.name if member else ln.member_id
        late = ln.days_late(today)
        print(f"   {title} - {name} - {late} day(s) late, fine so far {late * FINE_PER_DAY:.2f} EUR")


def member_report(lib: Library) -> None:
    member = lib.get_member(ask_non_empty("Member id: "))
    print(f"  Report for {member}")
    loans = [ln for ln in lib.loans if ln.member_id == member.member_id]
    if not loans:
        print("   No loans yet.")
    for ln in loans:
        title = lib.books[ln.isbn].title if ln.isbn in lib.books else ln.isbn
        status = f"returned {ln.return_date}" if ln.return_date else f"due {ln.due_date}"
        print(f"   - {title}: borrowed {ln.borrow_date}, {status}, fine {ln.fine:.2f}")


def show_stats(lib: Library) -> None:
    for key, value in lib.stats().items():
        print(f"   {key.replace('_', ' ').title():<16}: {value}")


MENU = {
    "1": ("List all books", show_books),
    "2": ("Search books", search_books),
    "3": ("Add a book", add_book),
    "4": ("Register a member", register_member),
    "5": ("List members", show_members),
    "6": ("Borrow a book", borrow),
    "7": ("Return a book", give_back),
    "8": ("Show overdue books", show_overdue),
    "9": ("Member report", member_report),
    "s": ("Statistics", show_stats),
    "0": ("Save and exit", None),
}


def print_menu(lib: Library) -> None:
    print(f"\n===== {lib.name} =====")
    for key, (label, _) in MENU.items():
        print(f" {key}. {label}")


def main() -> None:
    lib = Library.load()
    while True:
        print_menu(lib)
        try:
            choice = ask("Choose an option: ").lower()
        except (EOFError, KeyboardInterrupt):    # Ctrl+C / end of piped input
            print("\nInput closed.")
            break

        if choice == "0":
            break
        if choice not in MENU:
            print("  Unknown option, try again.")
            continue

        label, action = MENU[choice]
        print(f"--- {label} ---")
        try:
            action(lib)
            lib.save()                     # save after every change: no data loss
        except LibraryError as e:          # our business rules
            print(f"  Sorry: {e}")
        except ValueError as e:            # bad values (e.g. 0 copies)
            print(f"  Invalid value: {e}")
        except (EOFError, KeyboardInterrupt):
            print("\nInput closed.")
            break

    lib.save()
    print(f"Data saved to {DATA_FILE.name}. Goodbye!")


if __name__ == "__main__":
    main()
