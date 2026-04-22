#Запуск застосунку за допомогою Docker Compose

version: '3.8'

services:
  web:
    image: nginx:latest
    ports:
      - "8080:80"