# Серіалізація словника у рядок

# Напишіть програму, яка серіалізує словник у рядок з використанням модуля pickle,
# а потім десеріалізує цей словник із рядка.

import pickle

# Приклад словника для серіалізації
data = {
    'name': 'Alice',
    'age': 30,
    'city': 'Wonderland'
}

# Серіалізуємо словник data у байтовий рядок
serialized_data = pickle.dumps(data)

# Десеріалізуємо байтовий рядок назад у словник
deserialized_data = pickle.loads(serialized_data)

# Виводимо серіалізовані дані
print(serialized_data)

# Виводимо десеріалізований словник
print(deserialized_data)