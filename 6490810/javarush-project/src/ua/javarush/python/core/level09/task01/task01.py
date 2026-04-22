# Створюємо об'єкти.

# Створіть клас Car з атрибутами make, model і year.
# Додайте метод display_info(), який виводить інформацію про машину.
# Потім створіть об'єкт цього класу і викличте метод display_info().

# Напишіть тут ваш код
class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Make: {self.make}, Model: {self.model}, Year: {self.year}")


car = Car("Toyota", "Camry", 2020)
car.display_info()