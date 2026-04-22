def calculate_and_report(input_file, output_file):
    # 1. Відкриваємо вхідний файл для читання
    try:
        with open(input_file, 'r', encoding='utf-8') as f:
            # Читаємо рядки, прибираємо зайве та перетворюємо в числа
            numbers = [float(line.strip()) for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Помилка: файл {input_file} не знайдено")
        return

    # 2. Обчислюємо суму та середнє значення
    total_sum = sum(numbers)
    # Перевірка на порожній список, щоб не було ділення на нуль
    average = total_sum / len(numbers) if numbers else 0

    # 3. Відкриваємо вихідний файл для запису звіту
    with open(output_file, 'w', encoding='utf-8') as f:
        # Формат має бути строгим: "Сума: X, Середнє: Y"
        f.write(f"Сума: {total_sum}, Середнє: {average}")

# Запускаємо функцію
calculate_and_report('data.txt', 'report.txt')