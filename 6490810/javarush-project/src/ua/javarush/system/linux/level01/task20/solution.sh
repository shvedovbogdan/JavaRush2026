# Створюємо директорію task4 у домашній директорії
mkdir ~/task4

# Переходимо у створену директорію
cd ~/task4

# Створюємо файл testfile.txt і записуємо в нього потрібний текст
echo "Hello, Linux World!" > testfile.txt

# Створюємо піддиректорію backup
mkdir backup

# Копіюємо testfile.txt у папку backup під новою назвою backup_testfile.txt
cp testfile.txt backup/backup_testfile.txt

# Видаляємо оригінальний файл testfile.txt з поточної директорії
rm testfile.txt

# Відновлюємо файл, копіюючи його назад із backup та повертаючи назву testfile.txt
cp backup/backup_testfile.txt testfile.txt

# Перевіряємо вміст відновленого файла
cat testfile.txt