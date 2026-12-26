from models import LibraryItem, Book, Member, Magazine, DVD

book = Book("Python Airtribe 101", 1, "A. Rao")
magazine = Magazine("Tech Today", 2, 45)
dvd = DVD("Intro to Algorithms", 3, 120)
alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)


# 1. Borrowing with error handling
print("--- 1. Borrowing ---")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)


# 2. Borrow-limit error and not-borrowed error
print("\n--- 2. More errors ---")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

try:
    alice.return_item(dvd)  # should fail: Alice never borrowed it
except ValueError as e:
    print("Could not return:", e)

try:
    fee = alice.return_item(book, days_late=3)
    print(f"Alice returned '{book.title}', late fee: Rs {fee}")
except ValueError as e:
    print("Could not return:", e)

print("Alice now has:", alice.borrowed_titles())
print("Bob now has:", bob.borrowed_titles())


# 3. Polymorphism: one loop, no type checks
print("\n--- 3. Polymorphism ---")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))


# 4. Class attribute shared by all objects
print("\n--- 4. Class attribute ---")
print("Total items created:", LibraryItem.total_items)


# 5. Encapsulation and abstract class
print("\n--- 5. Encapsulation ---")
try:
    print(book.__available)
except AttributeError as e:
    print("AttributeError:", e)
print("Via is_available():", book.is_available())

try:
    LibraryItem("x", 1)
except TypeError as e:
    print("TypeError:", e)