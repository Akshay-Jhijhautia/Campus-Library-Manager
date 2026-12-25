from abc import ABC, abstractmethod


class LibraryItem(ABC):
    total_items = 0  # Class attribute shared by every item.

    def __init__(self, title, item_id):
        self.title = title
        self.item_id = item_id
        self.__available = True
        LibraryItem.total_items += 1

    def is_available(self):
        return self.__available

    def mark_borrowed(self):
        self.__available = False

    def mark_returned(self):
        self.__available = True

    @abstractmethod
    def late_fee(self, days_late):
        """Calculate the late fee using the concrete item's rate."""
        pass


class Book(LibraryItem):
    DAILY_RATE = 2

    def __init__(self, title, item_id, author):
        super().__init__(title, item_id)
        self.author = author

    def late_fee(self, days_late):
        return days_late * self.DAILY_RATE

    def describe(self):
        return f"Book: {self.title} by {self.author} (ID {self.item_id})"


# TODO: Add Magazine with a rate of 1 and an issue_number field.
# TODO: Add DVD with a rate of 5 and a duration_minutes field.


class Member:
    def __init__(self, name, member_id, max_items=3):
        self.name = name
        self.member_id = member_id
        self.max_items = max_items
        self.__borrowed = []

    def borrow(self, item):
        # TODO: Raise ValueError if the item is unavailable.
        # TODO: Raise ValueError if the borrowing limit is reached.
        # TODO: Mark the item borrowed and add it to the list.
        pass

    def return_item(self, item, days_late=0):
        # TODO: Raise ValueError if the member did not borrow the item.
        # TODO: Mark the item returned, remove it, and return the fee.
        pass

    def borrowed_titles(self):
        return [item.title for item in self.__borrowed]
