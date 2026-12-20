# Name: Abhishek Jakhmola | Roll No: 10050 | Unit: 3 | Question: 3.3
# OOP Library Management Capstone
from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not Book.valid_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def valid_isbn(isbn):
        digits = "".join(ch for ch in isbn if ch.isdigit())
        return len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name, borrow_limit=3):
        self.member_id, self.name = member_id, name
        self.borrow_limit = borrow_limit
        self.borrowed = {}
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.members = {}
        self.log = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.catalog[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, term):
        term = term.lower()
        return [b for b in self.catalog.values() if term in b.title.lower() or term in b.author.lower()]

    def issue(self, isbn, member_id):
        book, member = self.catalog[isbn], self.members[member_id]
        if not book.available: raise ValueError("Book is unavailable.")
        if len(member.borrowed) >= member.borrow_limit: raise ValueError("Member has reached borrowing limit.")
        due = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed[isbn] = due
        self.log.append(f"{date.today()}: issued {isbn} to {member_id}, due {due}")
        return due

    def return_book(self, isbn, member_id, returned_on=None):
        member, book = self.members[member_id], self.catalog[isbn]
        if isbn not in member.borrowed: raise ValueError("This member has not borrowed that book.")
        due = member.borrowed.pop(isbn)
        returned_on = returned_on or date.today()
        late_days = max(0, (returned_on - due).days)
        fine = late_days * 2.0
        member.fine_balance += fine
        book.available = True
        self.log.append(f"{returned_on}: returned {isbn} by {member_id}; fine Rs. {fine:.2f}")
        return fine

def main():
    library = Library()
    library.add_book(Book("9780135166307", "Python Crash Course", "Eric Matthes"))
    library.add_book(Book("9781492051367", "Learning Python", "Mark Lutz"))
    library.add_member(Member("M001", "Abhishek"))
    while True:
        print("\\n1 Search  2 Issue  3 Return  4 Show catalog/log  0 Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                for book in library.search(input("Title or author: ")):
                    print(book.isbn, book.title, "-", "Available" if book.available else "Issued")
            elif choice == "2":
                isbn = input("ISBN: ").strip()
                member_id = input("Member ID (M001): ").strip()
                print("Due date:", library.issue(isbn, member_id))
            elif choice == "3":
                isbn = input("ISBN: ").strip()
                member_id = input("Member ID (M001): ").strip()
                print("Fine: Rs.", library.return_book(isbn, member_id))
            elif choice == "4":
                for book in library.catalog.values():
                    print(book.isbn, book.title, book.available)
                print("Transaction log:", *library.log, sep="\\n")
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
        except (KeyError, ValueError) as error:
            print("Library error:", error)

if __name__ == "__main__":
    main()
