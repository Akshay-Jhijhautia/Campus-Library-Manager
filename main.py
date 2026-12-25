from models import Book, Member  # TODO: Also import Magazine and DVD.

book = Book("Python 101", 1, "A. Rao")
# TODO: Create one Magazine and one DVD.
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# Borrowing with error handling
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # Should fail once borrowing is implemented.
except ValueError as e:
    print("Could not borrow:", e)

# TODO: Trigger and catch the borrow-limit and not-borrowed errors.

# Polymorphism: one loop, no type checks
items = [book]  # TODO: Add the magazine and the DVD.
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))

# Class attribute shared by all items
print("Total items created:", Book.total_items)
