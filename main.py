from models import Book, DVD, LibraryItem, Magazine, Member


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Campus Science", 2, 12)
    dvd = DVD("Campus History", 3, 90)
    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    try:
        alice.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)
    else:
        print("Alice borrowed:", book.describe())

    try:
        bob.borrow(book)
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.borrow(magazine)
    except ValueError as e:
        print("Could not borrow:", e)
    else:
        print("Bob borrowed:", magazine.describe())

    try:
        bob.borrow(dvd)
    except ValueError as e:
        print("Could not borrow:", e)

    try:
        bob.return_item(book)
    except ValueError as e:
        print("Could not return:", e)

    print("Alice's borrowed titles:", ", ".join(alice.borrowed_titles()))
    print("Bob's borrowed titles:", ", ".join(bob.borrowed_titles()))

    print("Book available before return:", book.is_available())
    try:
        fee = alice.return_item(book, days_late=3)
    except ValueError as e:
        print("Could not return:", e)
    else:
        print(f"Alice returned {book.title}. Late fee: Rs {fee}")
    print("Book available after return:", book.is_available())

    # Each item implements the same methods with its own details and rate.
    for item in [book, magazine, dvd]:
        print(f"{item.describe()} -> late fee for 3 days: Rs {item.late_fee(3)}")

    print("Total items created:", LibraryItem.total_items)

    try:
        print(book.__available)
    except AttributeError:
        print("AttributeError: __available is private. Use is_available().")
    print("Book availability via is_available():", book.is_available())


if __name__ == "__main__":
    main()
