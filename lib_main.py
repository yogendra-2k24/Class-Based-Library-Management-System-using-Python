class Book:

    def __init__(self, title, author, pages):

        self.title = title
        self.author = author
        self.pages = pages

    def display(self):
        print(f"{self.title} - {self.author} - {self.pages} pages")

class Library:

    def __init__(self):

        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        for book in self.books:
            book.display()

    def find_by_author(self, author):

        for book in self.books:
            if book.author == author:
                return book

    def longest_book(self):

        longest = self.books[0]

        for book in self.books:
            if book.pages > longest.pages:
                longest = book

        return longest
    
    def remove_book(self, title):

        for book in self.books:
            if book.title == title:
                self.books.remove(book)
                return
            
    def total_books(self):

        return len(self.books)
    
    def save_to_file(self):

        with open("books.txt", "w") as file:

            for book in self.books:
                name, auth, page = book.title, book.author, book.pages
                file.write(f"{name} - {auth} - {page}\n")

        return


book1 = Book(
    "Atomic Habits",
    "James Clear",
    320
)

book2 = Book("deep Work", "cal newpor", 280)
book3 = Book("Python Handbook", "John Doe", 550)

library = Library()

library.add_book(book1)
library.add_book(book2)
library.add_book(book3)

library.show_books()

book = library.find_by_author("John Doe")
book.display()

book = library.longest_book()
book.display()

library.remove_book("Python Handbook")

library.show_books()

books = library.total_books()
print(books)

library.save_to_file()