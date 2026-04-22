# Прямокутники.

# Створіть клас Rectangle з конструктором, який приймає параметри width та height.
# Додайте метод area(), який повертає площу прямокутника.
# Створіть об'єкт цього класу та обчисліть його площу.

# Напишіть тут ваш код

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height


rectangle = Rectangle(5, 10)
print(rectangle.area())