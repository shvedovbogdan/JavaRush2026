# Створюємо кореневу папку website та вкладені папки assets, css, js і content
mkdir -p website/assets/css website/assets/js website/content

# Створюємо файл index.html у папці website
touch website/index.html

# Створюємо файл styles.css у папці css
touch website/assets/css/styles.css

# Створюємо файл script.js у папці js
touch website/assets/js/script.js

# Копіюємо всю папку assets у папку content
cp -r website/assets website/content

# Видаляємо папку js всередині папки assets
rm -r website/assets/js