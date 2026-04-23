# Створюємо директорію task1 у домашній директорії
mkdir -p ~/task1

# Переходимо у створену директорію
cd ~/task1

# Створюємо порожній файл testfile.txt
touch testfile.txt

# Відкриваємо файл у nano для редагування
nano testfile.txt

# Додаємо потрібний текст у файл, щоб він точно був у фінальному вмісті
echo "Hello, Linux World!" > testfile.txt

# Виводимо вміст файлу на екран
cat testfile.txt