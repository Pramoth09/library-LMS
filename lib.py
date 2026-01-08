class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        status = "Available" if self.is_available else "Borrowed"
        return f"[{self.isbn}] {self.title} by {self.author} ({status})"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def __str__(self):
        return f"Member: {self.name} (ID: {self.member_id})"


class Library:
    def __init__(self):
        self.books = {}    # Key: ISBN, Value: Book object
        self.members = {}  # Key: Member ID, Value: Member object

    def add_book(self, book):
        self.books[book.isbn] = book
        print(f"Book added: {book.title}")

    def register_member(self, member):
        self.members[member.member_id] = member
        print(f"Member registered: {member.name}")

    def lend_book(self, isbn, member_id):
        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if not book:
            print("Error: Book not found.")
        elif not member:
            print("Error: Member not registered.")
        elif not book.is_available:
            print(f"Error: '{book.title}' is already checked out.")
        else:
            book.is_available = False
            member.borrowed_books.append(book)
            print(f"Success: '{book.title}' lent to {member.name}.")

    def return_book(self, isbn, member_id):
        book = self.books.get(isbn)
        member = self.members.get(member_id)

        if book and member and book in member.borrowed_books:
            book.is_available = True
            member.borrowed_books.remove(book)
            print(f"Success: '{book.title}' returned by {member.name}.")
        else:
            print("Error: Return failed. Check ISBN and Member ID.")

    def display_books(self):
        print("\n--- Current Inventory ---")
        for book in self.books.values():
            print(book)

# --- Example Usage ---
my_library = Library()

# Add some books
my_library.add_book(Book("101", "The Great Gatsby", "F. Scott Fitzgerald"))
my_library.add_book(Book("102", "1984", "George Orwell"))

# Register a member
my_library.register_member(Member("M001", "Alice"))

# Perform transactions
my_library.lend_book("101", "M001")
my_library.display_books()

my_library.return_book("101", "M001")