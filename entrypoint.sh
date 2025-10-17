#!/bin/bash

# Ждем, пока база данных будет доступна
echo "Waiting for PostgreSQL..."
while ! nc -z db 5432; do
  sleep 0.1
done
echo "PostgreSQL started"

# Применяем миграции
python MuseumWS/manage.py migrate

# Загружаем фикстуры
python MuseumWS/manage.py loaddata MuseumWS/main/fixtures/groups.json

# Запускаем сервер
python MuseumWS/manage.py runserver 0.0.0.0:8000 