# Ітератор для колекції

# Напишіть клас CollectionIterator, який буде ітеруватися по довільній колекції (список, рядок і т.д.).
# Реалізуйте методи __iter__ та __next__.

# Напишіть тут ваш код
class CollectionIterator:
    def __init__(self, collection):
        self.collection = collection
        self.cursor = 0  # Поточна позиція в колекції

    def __iter__(self):
        # Метод __iter__ має повертати сам об'єкт-ітератор
        return self

    def __next__(self):
        # Перевіряємо, чи не вийшли ми за межі колекції
        if self.cursor < len(self.collection):
            # Отримуємо елемент за поточним індексом
            result = self.collection[self.cursor]
            # Зсуваємо курсор на наступний елемент
            self.cursor += 1
            return result

        # Якщо елементів більше немає, кидаємо виключення StopIteration
        raise StopIteration


# Приклад використання:
my_list = [10, 20, 30]
iterator = CollectionIterator(my_list)

print("Ітерація по списку:")
for item in iterator:
    print(item)

# Працює також і з рядками:
word_iterator = CollectionIterator("Python")
print("\nІтерація по рядку:")
for char in word_iterator:
    print(char)