# Використання класу Timer

# Напишіть програму, яка використовує клас Timer для виконання функції з затримкою
# та демонструє скасування таймера до його спрацювання.
#
# Write a program that uses the Timer class to execute a function with a delay
# and demonstrates cancelling the timer before it fires.

# Імпортуємо клас Timer з модуля threading
# Import the Timer class from the threading module
from threading import Timer

# Імпортуємо time, щоб додати невелику паузу для демонстрації
# Import time to add a small pause for demonstration
import time


# Створюємо функцію, яка мала б виконатися після затримки
# Create a function that would be executed after a delay
def delayed_function():
    # Виводимо повідомлення, якщо таймер все ж спрацює
    # Print a message if the timer actually fires
    print("Функція виконана.")
    print("Function executed.")


# Напишіть тут ваш код
# Write your code here

# Створюємо таймер:
# 2 — кількість секунд затримки
# delayed_function — функція, яку потрібно виконати пізніше
#
# Create a timer:
# 2 — delay in seconds
# delayed_function — the function to execute later
timer = Timer(2, delayed_function)

# Запускаємо таймер
# Start the timer
timer.start()

# Виводимо повідомлення, що таймер було запущено
# Print a message that the timer has been started
print("Таймер запущено.")
print("Timer started.")

# Робимо коротку паузу меншу за час таймера,
# щоб встигнути скасувати його до спрацювання
#
# Make a short pause shorter than the timer delay
# so we can cancel it before it fires
time.sleep(1)

# Скасовуємо таймер до його виконання
# Cancel the timer before it executes
timer.cancel()

# Виводимо повідомлення про скасування таймера
# Print a message that the timer has been cancelled
print("Таймер скасовано до виконання.")
print("Timer cancelled before execution.")

# Даємо ще трохи часу, щоб показати,
# що функція вже не буде викликана
#
# Wait a bit more to show
# that the function will not be called anymore
time.sleep(2)