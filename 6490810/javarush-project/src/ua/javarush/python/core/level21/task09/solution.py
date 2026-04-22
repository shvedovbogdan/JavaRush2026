import pandas as pd

# Читання даних з Excel-файлу "students.xlsx"
df = pd.read_excel("students.xlsx")

# Виведення перших п'яти рядків даних у вигляді DataFrame
print(df.head())