# Library Manager

Run with `python3 main.py` (on Windows: `python main.py`). Python 3.12+, no external packages.

## Reflection

**1. Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?**
LibraryItem is abstract because a generic "library item" is not something the library actually lends; only books, magazines and DVDs are. Making it abstract lets it hold the shared behaviour (title, ID, availability, total_items) while forcing every child class to supply its own late_fee(). If DVD forgets to write late_fee(), Python raises a TypeError as soon as we try to create a DVD object, so the mistake is caught immediately instead of failing later.

**2. What happens when you read item.__available from outside the class, and why do we use is_available() instead?**
Reading item.__available from outside raises an AttributeError, because Python renames the attribute inside the class (name mangling) to _LibraryItem__available, which hides it from normal outside access. We use is_available() so that the availability can only be changed through mark_borrowed() and mark_returned(). This keeps the data safe from accidental changes and lets the class control how its state is read and updated.

**3. What is the difference between LibraryItem.total_items and self.title?**
LibraryItem.total_items is a class attribute: there is a single copy shared by every item, and it counts how many items have been created. self.title is an instance attribute: each object has its own copy, so every item stores its own title. Changing one object's title does not affect the others, but total_items is updated through the class and is the same for all.
