# Використання ThreadLocal

# Напишіть програму, яка використовує клас ThreadLocal для зберігання даних, унікальних для кожного потоку.
#
# Write a program that uses the ThreadLocal class to store data unique to each thread.

# Імпортуємо модуль threading для роботи з потоками
# Import the threading module for working with threads
import threading

# Створюємо об'єкт local(), який зберігатиме окремі дані для кожного потоку
# Create a local() object that will store separate data for each thread
thread_local_data = threading.local()


# Створюємо функцію, яка буде виконуватися в кожному потоці
# Create a function that will be executed in each thread
def worker(value):
    # Записуємо унікальне значення в локальні дані потоку
    # Store a unique value in the thread-local data
    thread_local_data.value = value

    # Виводимо ім'я потоку та його унікальне значення
    # Print the thread name and its unique value
    print(f"Потік {threading.current_thread().name}: {thread_local_data.value}")
    print(f"Thread {threading.current_thread().name}: {thread_local_data.value}")


# Напишіть тут ваш код
# Write your code here

# Створюємо два потоки з різними значеннями
# Create two threads with different values
thread1 = threading.Thread(target=worker, args=("Дані потоку 1",), name="Thread-1")
thread2 = threading.Thread(target=worker, args=("Дані потоку 2",), name="Thread-2")

# Запускаємо обидва потоки
# Start both threads
thread1.start()
thread2.start()

# Чекаємо завершення обох потоків
# Wait for both threads to finish
thread1.join()
thread2.join()