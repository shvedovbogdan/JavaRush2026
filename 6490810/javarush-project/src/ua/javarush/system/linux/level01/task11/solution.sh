# Створюємо папку project із вкладеними папками src і docs  


# Створюємо файл readme.txt у папці docs  


# Копіюємо файл readme.txt із папки docs у папку src  


# Переміщуємо файл readme.txt із папки src у кореневу папку project

# Створюємо папку project і дві вкладені папки src та docs
mkdir -p project/src project/docs

# Створюємо порожній файл readme.txt у папці docs
touch project/docs/readme.txt

# Копіюємо файл readme.txt з docs у src
cp project/docs/readme.txt project/src/

# Переміщуємо файл readme.txt з папки src у корінь папки project
mv project/src/readme.txt project/
