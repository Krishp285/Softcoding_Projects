class Member():
    total_members = 0
    def __init__(self, member_id, name,issued_books):
        self.member_id = member_id
        self.name = name
        self.issued_books = issued_books
        Member.total_members += 1
    def issueBook(self, book):
        if book.available:
            book.issueBook()
            self.issued_books.append(book)
        else:
            print(f"Book '{book.title}' is not available for issue.")

    def returnBook(self, book):
        if book in self.issued_books:
            book.returnBook()
            self.issued_books.remove(book)
        else:
            print(f"Book '{book.title}' was not issued to member '{self.name}'.")

    def displayMember(self):
        print(f"Member ID: {self.member_id}, Name: {self.name}, Issued Books: {[book.title for book in self.issued_books]}")