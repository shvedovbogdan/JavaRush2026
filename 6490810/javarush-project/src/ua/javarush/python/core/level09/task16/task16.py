# Супер-екшен.

# Створіть два базових класи BaseA і BaseB, кожен з яких має метод action().
# Створіть похідний клас Derived з перевизначеним методом action(), який викликає метод super().action().
# Викличте метод action() у об'єкта класу Derived і проаналізуйте порядок виклику методів.

# Напишіть тут ваш код

# Створюємо перший базовий клас BaseA
class BaseA:
    # Метод action у першому базовому класі
    def action(self):
        print("Action from BaseA")


# Створюємо другий базовий клас BaseB
class BaseB:
    # Метод action у другому базовому класі
    def action(self):
        print("Action from BaseB")


# Створюємо похідний клас Derived, який наслідується від BaseA і BaseB
class Derived(BaseA, BaseB):
    # Перевизначаємо метод action у похідному класі
    def action(self):
        # Спочатку виводимо повідомлення з похідного класу
        print("Action from Derived")
        # Потім викликаємо метод наступного класу за MRO через super()
        super().action()


# Створюємо об'єкт похідного класу
derived = Derived()

# Викликаємо метод action для об'єкта Derived
derived.action()