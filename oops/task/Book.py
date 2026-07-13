from abc import ABC, abstractmethod
class Book(ABC):
    def __init__(self, book_id, title, author, available):
        self._book_id = book_id
        self._title = title
        self._author = author
        self._available = available

    def diplayDetails(self):
        print(f"Book ID: {self._book_id}, Title: {self._title}, Author: {self._author}, Available: {self._available}")


    def issueBook(self):
        if self._available:
            self._available = False
            print(f"Book '{self._title}' has been issued.")
        else:
            print(f"Book '{self._title}' is not available for issue.")

    def returnBook(self):
        if not self._available:
            self._available = True
            print(f"Book '{self._title}' has been returned.")
        else:
            print(f"Book '{self._title}' was not issued.")

    @abstractmethod
    def calculateFine(self, days):
        pass

    @property # getter
    def available(self):
        return self._available
    
    @available.setter #setter
    def available(self, value):
        self._available = value

    @property
    def book_id(self):
        return self._book_id

    @property
    def title(self):
        return self._title

    @property
    def author(self):
        return self._author