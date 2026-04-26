# Аналіз стек-трейс

# Напишіть функцію complex_operation, яка викликає декілька вкладених функцій і може викликати виключення.
# Якщо виникає виключення, перехопіть його і витягніть "сирі" відомості про
# трасування стека з використанням traceback.extract_tb().
# Виведіть інформацію про кожен фрейм стека (файл, рядок, ім'я функції, текст рядка).

# Напишіть тут ваш код

import traceback


def complex_operation():
    def first():
        second()

    def second():
        third()

    def third():
        1 / 0

    try:
        first()
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)
        for frame in tb:
            print(frame.filename, frame.lineno, frame.name, frame.line)