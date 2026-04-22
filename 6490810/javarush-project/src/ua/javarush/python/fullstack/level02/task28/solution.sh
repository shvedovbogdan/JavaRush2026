# Створіть іменований том:
sudo docker volume create app_data

# Запустіть контейнер з монтуванням тому:
sudo docker run -d --name app_container -v app_data:/data nginx