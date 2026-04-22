# Бібліотека.

# Створіть клас Library, який буде представляти бібліотеку книг.
# Додайте метод __str__, який буде повертати рядок з інформацією про бібліотеку з переліком книг, та метод __len__,
# який буде повертати кількість книг у бібліотеці.
# Створіть об'єкт класу Library, додайте в нього декілька книг і
# виведіть інформацію про бібліотеку та кількість книг.

# Оголошуємо клас Library для зберігання книг
class Library:
    # Конструктор класу, який створює порожній список книг
    def __init__(self):
        self.books = []

    # Метод для додавання однієї книги до списку
    def add_book(self, book):
        self.books.append(book)

    # Спеціальний метод для красивого виводу об'єкта як рядка
    def __str__(self):
        return f"Library books: {', '.join(self.books)}"

    # Спеціальний метод для отримання кількості книг через len()
    def __len__(self):
        return len(self.books)


# Створюємо об'єкт бібліотеки
library = Library()

# Додаємо кілька книг у бібліотеку
library.add_book("Harry Potter and the Philosopher's Stone")
library.add_book("The Great Gatsby")
library.add_book("1984")

# Виводимо список книг через метод __str__
print(library)

# Виводимо кількість книг через метод __len__
print(f"Number of books in library: {len(library)}")