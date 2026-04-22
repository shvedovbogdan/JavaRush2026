# Крок 1: Створюємо нове віртуальне середовище з ім'ям "myenv"
python -m venv myenv

# Крок 2: Активуємо віртуальне середовище
source myenv/bin/activate

# Крок 3: Встановлюємо бібліотеки pandas та openpyxl за допомогою pip
pip install pandas openpyxl

# Крок 4: Перевіряємо установку, виводячи версії pandas та openpyxl
pip show pandas
pip show openpyxl