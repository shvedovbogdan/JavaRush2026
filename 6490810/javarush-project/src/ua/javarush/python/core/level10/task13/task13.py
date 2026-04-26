# Користувацьке виключення

# Створіть користувацьке виключення InvalidAgeError, яке буде викликатися у функції check_age,
# якщо вік менше 0 або більше 150. Обробіть це виключення в блоці try-except.

# Напишіть тут ваш код
class InvalidAgeError(Exception):
    pass


def check_age(age):
    if age < 0 or age > 150:
        raise InvalidAgeError("Invalid age")


try:
    age = int(input("Enter your age: "))
    check_age(age)
    print("Age is valid.")
except InvalidAgeError as e:
    print(e)
except ValueError:
    print("Please enter a valid integer for age.")