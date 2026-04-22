# Автопарк.

# Напишіть функцію check_subclass для перевірки, чи є один клас підкласом іншого.
# Використовуйте функцію issubclass() для виконання перевірки.
# Потім створіть класи Vehicle, Car, Bicycle, і перевірте, чи є Car і Bicycle підкласами Vehicle.

# Напишіть тут ваш код

# Створюємо базовий клас Vehicle
class Vehicle:
    pass


# Створюємо клас Car як підклас Vehicle
class Car(Vehicle):
    pass


# Створюємо клас Bicycle як підклас Vehicle
class Bicycle(Vehicle):
    pass


# Функція перевіряє, чи є один клас підкласом іншого
def check_subclass(child_class, parent_class):
    return issubclass(child_class, parent_class)


# Перевіряємо, чи є Car підкласом Vehicle
print(check_subclass(Car, Vehicle))

# Перевіряємо, чи є Bicycle підкласом Vehicle
print(check_subclass(Bicycle, Vehicle))