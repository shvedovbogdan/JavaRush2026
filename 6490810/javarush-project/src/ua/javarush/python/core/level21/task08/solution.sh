# Створення віртуального середовища в директорії 'venv'
python -m venv venv

# Активація віртуального середовища
source venv/bin/activate

# Встановлення необхідних бібліотек
pip install pandas openpyxl

# Виведення версій встановлених бібліотек
pip show pandas
pip show openpyxl

# Деактивація віртуального середовища
deactivate