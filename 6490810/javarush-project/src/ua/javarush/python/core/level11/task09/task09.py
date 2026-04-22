# Створення простого ітератора

# Напишіть клас SimpleIterator, який буде ітеруватися по послідовності чисел від start до end.
# Реалізуйте методи __iter__ і __next__.

# Напишіть тут ваш код

class SimpleIterator:
    def __init__(self, start, end):
        self.current = start
        self.end = end

    def __iter__(self):
        # Метод __iter__ дозволяє використовувати об'єкт у циклі for
        return self

    def __next__(self):
        # Перевіряємо, чи ми ще не дійшли до кінця
        if self.current <= self.end:
            result = self.current
            self.current += 1  # Збільшуємо лічильник для наступного кроку
            return result
        else:
            # Коли числа закінчилися, зупиняємо ітерацію
            raise StopIteration

# Приклад використання:
# Створюємо ітератор від 1 до 5
my_iter = SimpleIterator(1, 5)

print("Починаємо ітерацію:")
for number in my_iter:
    print(number)