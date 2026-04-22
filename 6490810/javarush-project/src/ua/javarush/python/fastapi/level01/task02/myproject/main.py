from fastapi import FastAPI

# Створюємо екземпляр застосунку FastAPI
app = FastAPI()

# Визначаємо endpoint для обробки GET-запиту за адресою /hi

async def hi():
    # Повертаємо JSON-відповідь із ключем "message" та значенням "Hi!"
    return {"message": "Hi!"}