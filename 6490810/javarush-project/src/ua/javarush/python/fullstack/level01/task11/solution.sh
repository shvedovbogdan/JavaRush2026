# Створення нової мережі з іменем app_network
docker network create app_network

# Підключення контейнера з іменем app_container до мережі app_network
docker network connect app_network app_container

# Виведення списку всіх доступних мереж
docker network ls

# Відключення контейнера app_container від мережі app_network
docker network disconnect app_network app_container