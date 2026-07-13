from Book import Book
class Library():
    total_books = 0
    def __init__(self,books,members):
        self.books = books
        self.members = members
        Library.total_books += len(books)
    
    def addBook(self, book):
        self.books.append(book)
        Library.total_books += 1
        print(f"Book '{book.title}' added to the library.")

    def registerMember(self, member):
        self.members.append(member)
        print(f"Member '{member.name}' registered to the library.")

    def displayBooks(self):
        for book in self.books:
            book.diplayDetails()

    def issueBook(self, member, book):
        member.issueBook(book)

    def returnBook(self, member, book):
        member.returnBook(book)

    def searchBook(self,title):
        for book in self.books:
            if book.title == title:
                return book
        print(f"Book '{title}' not found.")
        return None

    def libraryReport(self):
        print(f"Total books in library: {Library.total_books}")
    
    @staticmethod
    def validateBookID(book_id):
        if book_id.startswith("B") and book_id[1:].isdigit():
            return True
        else:
            print("Invalid book ID. Please enter a valid book ID (e.g., B001).")
            return False