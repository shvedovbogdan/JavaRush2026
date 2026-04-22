#!/bin/bash

# Оновлення списку пакетів
sudo apt update

# Встановлення необхідних пакетів
sudo apt install -y ca-certificates curl gnupg lsb-release

# Додавання GPG ключа Docker
sudo install -m 0755 -d /etc/apt/keyrings
sudo curl -fsSL https://download.docker.com/linux/ubuntu/gpg -o /etc/apt/keyrings/docker.asc
sudo chmod a+r /etc/apt/keyrings/docker.asc

# Додавання Docker репозиторію
sudo tee /etc/apt/sources.list.d/docker.sources <<EOF
Types: deb
URIs: https://download.docker.com/linux/ubuntu
Suites: $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}")
Components: stable
Architectures: $(dpkg --print-architecture)
Signed-By: /etc/apt/keyrings/docker.asc
EOF

# Оновлення списку пакетів після додавання репозиторію Docker
sudo apt update

# Встановлення Docker Engine
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Запуск Docker і налаштування його для автозапуску
sudo systemctl start docker
sudo systemctl enable docker

# Перевірка версії Docker
docker --version