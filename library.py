class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        self.is_available = True

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            return f"{self.title} została wypożyczona."
        return f"{self.title} jest już wypożyczona."

    def return_book(self):
        self.is_available = True
        return f"{self.title} została zwrócona."
class Library:
    def __init__(self):
        self.books = [
            Book("Pan Tadeusz","Adam Mickiewicz", 1834),
            Book("Lalka","Bolesław Prus", 1890),
            Book("1984","George Orwell", 1949)
        ]

    def add_book(self, title, author, year):
        book = Book(title, author, year)
        self.books.append(book)
        return f"Książka '{title}' została dodana do biblioteki."

    def list_books(self):
        if not self.books:
            return "Biblioteka jest pusta."

        result = "Lista książek w bibliotece:\n"
        for i, book in enumerate(self.books, 1):
            status = "dostępna" if book.is_available else "wypożyczona"
            result += f"{i}. '{book.title}' - {book.author} ({book.year}) - {status}\n"
        return result

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.borrow_book()
        return f"Książka '{title}' nie została znaleziona."

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book.return_book()
        return f"Książka '{title}' nie została znaleziona."