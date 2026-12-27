# Library Manager Reflection

### 1. Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?
`LibraryItem` is abstract because it represents a general library item concept rather than a specific type, and there is no single late-fee formula that applies to every item. Marking `late_fee()` with `@abstractmethod` acts as a contract requiring every child class to implement its own version. If `DVD` forgets to implement `late_fee()`, Python raises a `TypeError` as soon as you try to create a `DVD` object.

### 2. What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?
Trying to read `item.__available` from outside the class raises an `AttributeError` because Python uses name mangling on double-underscore attributes (internally renaming it to `_LibraryItem__available`). Using `is_available()` enforces encapsulation by providing safe, read-only access to the item's status without exposing internal state. This ensures availability can only be changed through the controlled `mark_borrowed()` and `mark_returned()` methods.

### 3. What is the difference between `LibraryItem.total_items` and `self.title`?
`LibraryItem.total_items` is a class attribute shared across all `LibraryItem` objects and its subclasses, keeping a single running count of how many items have been created. `self.title` is an instance attribute unique to each individual object, so changing one item's title does not affect any other item.