from Book import Book
class AcademicBook(Book):
    def __init__(self, book_id, title, author, available):
        super().__init__(book_id, title, author, available)
    def calculateFine(self, days):
        fine_per_day = 2  
        total_fine = days * fine_per_day
        print(f"Total fine for {days} days: ${total_fine}")

class NovelBook(Book):
    def __init__(self, book_id, title, author, available):
        super().__init__(book_id, title, author, available)
    def calculateFine(self, days):
        fine_per_day = 5  
        total_fine = days * fine_per_day
        print(f"Total fine for {days} days: ${total_fine}")

class Magazine(Book):
    def __init__(self, book_id, title, author, available):
        super().__init__(book_id, title, author, available)
    def calculateFine(self, days):
        fine_per_day = 1
        total_fine = days * fine_per_day
        print(f"Total fine for {days} days: ${total_fine}")
