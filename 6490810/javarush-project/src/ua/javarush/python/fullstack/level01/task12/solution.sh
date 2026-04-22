# Створення нового Docker тома з іменем data_volume
docker volume create data_volume

# Перегляд інформації про створений том data_volume
docker volume inspect data_volume

# Запуск контейнера та монтування тома data_volume за шляхом /data
docker run -d --name my_container -v data_volume:/data nginx

# Видалення контейнера my_container та тома data_volume
docker rm -f my_container
docker volume rm data_volume