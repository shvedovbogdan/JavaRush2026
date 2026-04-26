# Створення та видалення директорій

# Напишіть програму, яка створює нову директорію new_directory.
# Потім створює вкладену директорію parent_directory/child_directory.
# А потім видаляє створені директорії.

# Створення та видалення директорій

# Імпортуємо модуль os для роботи з директоріями
import os

# Імпортуємо модуль shutil, бо він зручно видаляє директорії разом із вкладеними елементами
import shutil


# Створення директорії new_directory
# os.mkdir() створює одну нову директорію
os.mkdir("new_directory")

# Створення вкладеної директорії parent_directory/child_directory
# os.makedirs() створює одразу весь вкладений шлях
os.makedirs("parent_directory/child_directory")

# Видалення директорії new_directory
# os.rmdir() видаляє порожню директорію
os.rmdir("new_directory")

# Видалення вкладеної директорії parent_directory/child_directory
# Спочатку видаляємо child_directory
os.rmdir("parent_directory/child_directory")

# Після цього видаляємо parent_directory,
# бо вона вже стала порожньою
os.rmdir("parent_directory")