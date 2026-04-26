# Виправляємо глобальні змінні.

# Виправте код функції:

x = 10

def foo_correct():
    global x
    x += 1
    print(x)

foo_correct()  # Вивід: 11