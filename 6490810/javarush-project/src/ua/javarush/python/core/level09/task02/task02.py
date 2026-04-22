# Створюємо класи.

# Створіть клас Library з атрибутом books, який є списком книг.
# Додайте методи add_book(book) для додавання книги до бібліотеки
# та display_books() для виводу списку всіх книг.
# Створіть об'єкт класу Library, додайте кілька книг і виведіть список книг, використовуючи методи об'єкта.

# Напишіть тут ваш код

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def display_books(self):
        print(self.books)


library = Library()
library.add_book("Harry Potter")
library.add_book("The Hobbit")
library.add_book("1984")
library.display_books()