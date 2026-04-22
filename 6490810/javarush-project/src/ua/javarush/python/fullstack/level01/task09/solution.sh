# Запуск контейнера з образом nginx у фоновому режимі з ім'ям web_container

# Виведення списку запущених контейнерів

# Зупинка контейнера web_container

# Перезапуск контейнера web_container

# Зупинка контейнера web_container перед видаленням

# Видалення контейнера web_container


docker run -d --name web_container nginx
docker ps
docker stop web_container
docker start web_container
docker stop web_container
docker rm web_container