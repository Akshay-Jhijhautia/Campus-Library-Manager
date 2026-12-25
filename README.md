# Campus Library Manager

This Python project models a campus library that lends books, magazines, and
DVDs. The demo shows how members borrow and return items, how late fees are
calculated, and how invalid actions produce readable messages.

## Run the demo

Use Python 3.12 or later. The project uses only the Python standard library.
Run the demo from the repository root.

```sh
python3 main.py
```

On Windows, use `python main.py` if `python3` is unavailable.

## Class structure

- `LibraryItem` stores the common title, item ID, and availability. It also
  tracks how many items have been created.
- `Book`, `Magazine`, and `DVD` inherit from `LibraryItem`. Each adds its own
  detail and description and charges a daily late fee of Rs 2, Rs 1, or Rs 5,
  respectively.
- `Member` keeps a private list of borrowed items. When borrowing, it checks
  availability and the member's limit. When returning, it checks that the
  member borrowed the item.

## Reflection

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to implement `late_fee()`?

`LibraryItem` defines the behavior shared by all library items and requires
each concrete subclass to supply its own fee calculation. If `DVD` omits
`late_fee()`, it remains abstract and Python raises a `TypeError` when you try
to create a `DVD` instance.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError`
because Python renames the double-underscore attribute internally through name
mangling. The public `is_available()` method lets callers check availability
without depending on the internal attribute name.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute that counts all items created
across the subclasses. `self.title` is an instance attribute, so each item
stores its own title.
