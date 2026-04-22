# Захищайтеcь.

# Створіть клас Car, який буде мати публічний атрибут brand і захищений атрибут _model_.
# Додайте методи для отримання та встановлення значення захищеного атрибута _model.
# Створіть об'єкт класу Car, встановіть значення атрибутів та виведіть їх на екран.

# Напишіть тут ваш код

class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self._model = model

    def get_model(self):
        return self._model

    def set_model(self, model):
        self._model = model


car = Car("Toyota", "Camry")
print(car.brand)
print(car.get_model())

car.set_model("Corolla")
print(car.brand)
print(car.get_model())