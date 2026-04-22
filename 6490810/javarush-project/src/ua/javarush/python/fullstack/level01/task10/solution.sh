# Завантаження образа nginx з тегом latest із Docker Hub
docker pull nginx:latest

# Збірка образа із Dockerfile, який знаходиться в поточному каталозі, та призначення йому тегу my_custom_image
docker build -t my_custom_image .

# Виведення списку локальних образів
docker images

# Видалення образа my_custom_image
docker rmi my_custom_image