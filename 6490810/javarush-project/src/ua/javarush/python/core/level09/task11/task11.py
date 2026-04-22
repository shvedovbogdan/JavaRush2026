# Поліморфізм.

# Створіть базовий клас Shape з методом area, який буде повертати площу фігури.
# Потім створіть дочірні класи Circle та Rectangle, які будуть перевизначати метод area для розрахунку площі своїх фігур.
# Використовуйте поліморфізм, щоб створити список фігур та обчислити їх площі.

# Підключаємо модуль math для обчислення площі кола через число pi
import math


# Створюємо базовий клас Shape
class Shape:
    # Базовий метод area має бути перевизначений у дочірніх класах
    def area(self):
        raise NotImplementedError("Subclasses should implement this method!")


# Створюємо клас Circle, який успадковується від Shape
class Circle(Shape):
    # Конструктор приймає радіус кола
    def __init__(self, radius):
        self.radius = radius

    # Перевизначаємо метод area для обчислення площі кола
    def area(self):
        return math.pi * self.radius ** 2


# Створюємо клас Rectangle, який теж успадковується від Shape
class Rectangle(Shape):
    # Конструктор приймає ширину та висоту прямокутника
    def __init__(self, width, height):
        self.width = width
        self.height = height

    # Перевизначаємо метод area для обчислення площі прямокутника
    def area(self):
        return self.width * self.height


# Створюємо список фігур різних типів
shapes = [Circle(5), Rectangle(4, 6), Circle(3)]

# Для кожної фігури викликаємо її власну реалізацію методу area
areas = [shape.area() for shape in shapes]

# Виводимо площу кожної фігури окремо
for area in areas:
    print(area)