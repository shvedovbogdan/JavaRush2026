# 1. Створюємо директорію task3 у домашній директорії
mkdir -p ~/task3

# 2. Переходимо у створену директорію
cd ~/task3

# 3. Створюємо текстовий файл testfile.txt і записуємо в нього потрібний текст
echo "Hello, Linux World!" > testfile.txt

# 4. Створюємо піддиректорію backup всередині task3
mkdir backup

# 5. Копіюємо файл testfile.txt у піддиректорію backup під новим ім'ям backup_testfile.txt
cp testfile.txt backup/backup_testfile.txt

# 6. Перевіряємо, що файл testfile.txt є в поточній директорії
ls

# 7. Перевіряємо, що файл backup_testfile.txt є в папці backup
ls backup