# Базові класи.

# Створіть два базові класи Base1 і Base2, кожен з яких має метод describe().
# Створіть похідний клас Combined, який наслідує від обох базових класів.
# Реалізуйте метод describe() в кожному базовому класі. Викличте метод describe() у об'єкта класу Combined.

# Напишіть тут ваш код

# Створюємо перший базовий клас Base1
class Base1:
    # Метод describe повертає опис першого базового класу
    def describe(self):
        return "This is Base1"


# Створюємо другий базовий клас Base2
class Base2:
    # Метод describe повертає опис другого базового класу
    def describe(self):
        return "This is Base2"


# Створюємо похідний клас Combined, який наслідується від двох базових класів
class Combined(Base1, Base2):
    pass


# Створюємо об'єкт класу Combined
combined = Combined()

# Викликаємо метод describe для об'єкта Combined
print(combined.describe())