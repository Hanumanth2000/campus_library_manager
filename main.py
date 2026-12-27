from models import Book, Magazine, DVD, Member

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 42)
dvd = DVD("Inception", 3, 148)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)
except ValueError as e:
    print("Could not borrow:", e)


try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)
except ValueError as e:
    print("Borrow limit error:", e)

try:
    alice.return_item(dvd, days_late=2)
except ValueError as e:
    print("Return error:", e)


items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))


print("Total items created:", Book.total_items)