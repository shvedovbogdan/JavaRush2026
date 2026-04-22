# Супермашини.

# Створіть базовий клас Vehicle, який буде мати атрибути brand і model.
# Потім створіть дочірній клас Car, який буде наслідувати від Vehicle і додавати атрибут fuel_type.
# Використовуйте метод super() для виклику конструктора базового класу.

# Напишіть тут ваш код

# Створюємо базовий клас Vehicle
class Vehicle:
    # Конструктор базового класу приймає бренд і модель
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


# Створюємо дочірній клас Car, який успадковується від Vehicle
class Car(Vehicle):
    # Конструктор дочірнього класу приймає бренд, модель і тип пального
    def __init__(self, brand, model, fuel_type):
        # Викликаємо конструктор базового класу через super()
        super().__init__(brand, model)
        # Додаємо новий атрибут, який є тільки у класу Car
        self.fuel_type = fuel_type


# Створюємо об'єкт класу Car
car = Car("Toyota", "Camry", "Petrol")

# Виводимо значення атрибутів об'єкта на екран
print(car.brand)
print(car.model)
print(car.fuel_type)