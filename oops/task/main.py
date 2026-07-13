from library import Library
from Book import Book
from Member import Member
from Fine import AcademicBook, NovelBook, Magazine
library = Library([], [])
while True:
    print("\nLibrary Management System")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Display Books")
    print("4. Display Members")
    print("5. Issue Book")
    print("6. Return Book")
    print("7. Search Book")
    print("8. Library Report")
    print("9. Exit")
    choice = int(input("enter your choice: "))
    match choice:
        case 1:
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Book Author: ")
            category = input("Enter Book Category (1.Academic/2.Novel/3.Magazine): ")
            if category == "1":
                book = AcademicBook(book_id, title, author, True)
            elif category == "2":
                book = NovelBook(book_id, title, author, True)
            elif category == "3":
                book = Magazine(book_id, title, author, True)
            else:
                print("Invalid category. Book not added.")
                continue
            library.addBook(book)
        
        case 2:
            member_id = input("Enter Member ID: ")
            name = input("Enter Member Name: ")
            issued_books = []
            member = Member(member_id, name, issued_books)
            library.registerMember(member)

        case 3:
            library.displayBooks()

        case 4:
            for member in library.members:
                member.displayMember()

        case 5:
            member_id = input("Enter Member ID: ")
            book_id = input("Enter Book ID: ")
            member = next((m for m in library.members if m.member_id == member_id), None)
            book = next((b for b in library.books if b.book_id == book_id), None)
            if member and book:
                member.issueBook(book)
            else:
                print("Member or book not found.")
            
        case 6:
            member_id = input("Enter Member ID: ")
            book_id = input("Enter Book ID: ")
            member = next((m for m in library.members if m.member_id == member_id), None)
            book = next((b for b in library.books if b.book_id == book_id), None)
            if member and book:
                member.returnBook(book)
            else:
                print("Member or book not found.")

        case 7:
            title = input("Enter Book Title to search: ")
            found_book = library.searchBook(title)
            if found_book:
                found_book.diplayDetails()

        case 8:
            library.libraryReport()
        case 9:
            print("Exiting...")
            break