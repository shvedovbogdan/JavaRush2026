# Переупаковка винятку

# Напишіть функцію validate_input, яка приймає рядок і перевіряє,
# що він не порожній і що його довжина не перевищує 10 символів.
# Якщо рядок порожній, запустіть ValueError з повідомленням "Input cannot be empty".
# Якщо рядок занадто довгий, запустіть ValueError з повідомленням "Input is too long".
# Потім перехопіть це виняток і переупакуйте його у користувацький виняток InputValidationError,
# зберігши початковий виняток як причину.

# Напишіть тут ваш код

# Приклад використання:
    class InputValidationError(Exception):
        def __init__(self, message, original_exception):
            super().__init__(message)
            self.original_exception = original_exception


    def validate_input(text):
        try:
            if text == "":
                raise ValueError("Input cannot be empty")
            if len(text) > 10:
                raise ValueError("Input is too long")
            return text
        except ValueError as e:
            raise InputValidationError("Validation failed", e)


    try:
        validate_input("")
    except InputValidationError as e:
        print(f"Caught custom exception: {e}")
        print(f"Original exception: {e.original_exception}")