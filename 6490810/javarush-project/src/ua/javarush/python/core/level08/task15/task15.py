 # Робота з директоріями.

# Напишіть програму, яка створює директорію, переходить у неї, створює файл всередині цієї директорії,
# записує в файл текст, а потім читає та виводить його вміст.
# Програма повинна:
# Створити директорію test_directory.
# Перейти в директорію test_directory.
# Створити файл test_file.txt і записати в нього рядок "Hello, World!".
# Прочитати вміст файлу test_file.txt і вивести його на екран.
# Видалити файл і директорію.

# Напишіть тут ваш код

import os

os.mkdir("test_directory")
os.chdir("test_directory")

with open("test_file.txt", "w") as file:
    file.write("Hello, World!")

with open("test_file.txt", "r") as file:
    print(file.read())

os.remove("test_file.txt")
os.chdir("..")
os.rmdir("test_directory")
