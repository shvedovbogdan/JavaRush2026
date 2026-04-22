# Машини.

# Створіть базовий клас Vehicle, який буде мати атрибут brand.
# Потім створіть два дочірніх класи Car і Motorcycle, які будуть наслідувати від Vehicle
# та додавати свої унікальні атрибути та методи.
# Наприклад, клас Car може мати метод drive, а клас Motorcycle — метод ride.


# Базовий клас Vehicle з загальним атрибутом brand
class Vehicle:
    # Конструктор базового класу зберігає бренд транспорту
    def __init__(self, brand):
        self.brand = brand


# Дочірній клас Car успадковується від Vehicle
class Car(Vehicle):
    # Конструктор автомобіля приймає бренд і модель
    def __init__(self, brand, model):
        # Викликаємо конструктор батьківського класу для brand
        super().__init__(brand)
        # Зберігаємо модель автомобіля
        self.model = model

    # Унікальний метод для автомобіля
    def drive(self):
        return f"{self.brand} {self.model} is driving."


# Дочірній клас Motorcycle успадковується від Vehicle
class Motorcycle(Vehicle):
    # Конструктор мотоцикла приймає бренд і модель
    def __init__(self, brand, model):
        # Передаємо brand у базовий клас
        super().__init__(brand)
        # Зберігаємо модель мотоцикла
        self.model = model

    # Унікальний метод для мотоцикла
    def ride(self):
        return f"{self.brand} {self.model} is riding."


# Створюємо об'єкт класу Car
car = Car("Toyota", "Corolla")
# Виводимо результат методу drive
print(car.drive())

# Створюємо об'єкт класу Motorcycle
motorcycle = Motorcycle("Yamaha", "R1")
# Виводимо результат методу ride
print(motorcycle.ride())