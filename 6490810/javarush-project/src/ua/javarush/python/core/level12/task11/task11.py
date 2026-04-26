# Копіювання файлу

# Напишіть програму, яка копіює файл source.txt у файл destination.txt

# Напишіть тут ваш код

# Копіювання файлу

# Відкриваємо файл source.txt у режимі читання ("r")
# З цього файлу будемо зчитувати вміст
source_file = open("source.txt", "r")

# Зчитуємо весь текст із файлу source.txt у змінну content
content = source_file.read()

# Відкриваємо файл destination.txt у режимі запису ("w")
# Якщо файл не існує — він буде створений
# Якщо існує — його вміст буде перезаписаний
destination_file = open("destination.txt", "w")

# Записуємо вміст, прочитаний із source.txt, у destination.txt
destination_file.write(content)

# Закриваємо файл source.txt після завершення читання
source_file.close()

# Закриваємо файл destination.txt після завершення запису
destination_file.close()