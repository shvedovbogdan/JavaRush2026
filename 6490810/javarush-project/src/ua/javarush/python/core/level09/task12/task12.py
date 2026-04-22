# Тваринний світ.

# Створіть базовий клас Animal з методом make_sound, який буде повертати рядок "Ууууууу!".
# Потім створіть дочірні класи Dog та Cat, які будуть перевизначати метод make_sound
# і використовувати super() для виклику методу батьківського класу.

# Напишіть тут ваш код

# Створюємо базовий клас Animal
class Animal:
    # Базовий метод make_sound повертає спільний звук
    def make_sound(self):
        return "Ууууууу!"


# Створюємо дочірній клас Dog, який успадковується від Animal
class Dog(Animal):
    # Перевизначаємо метод make_sound для собаки
    def make_sound(self):
        # Беремо базовий звук із батьківського класу
        parent_sound = super().make_sound()
        # Додаємо до нього звук собаки
        return parent_sound + " Гав-гав!"


# Створюємо дочірній клас Cat, який теж успадковується від Animal
class Cat(Animal):
    # Перевизначаємо метод make_sound для кота
    def make_sound(self):
        # Отримуємо базовий звук через super()
        parent_sound = super().make_sound()
        # Додаємо до нього звук кота
        return parent_sound + " Мяу-мяу!"


# Створюємо об'єкт класу Dog
dog = Dog()
# Створюємо об'єкт класу Cat
cat = Cat()

# Виводимо звук собаки
print(dog.make_sound())
# Виводимо звук кота
print(cat.make_sound())