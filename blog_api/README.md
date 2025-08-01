# Blog API

Простое REST API для блога на Django + DRF с JWT-аутентификацией.

---

## Функционал

- Пользователи могут создавать, читать, обновлять и удалять свои посты
- Публикация постов (`is_published`)
- Комментарии к постам с одобрением
- JWT-аутентификация
- Пагинация
- Swagger-документация

---

## Установка и запуск

# Запуск без Docker:

python -m venv venv
source venv/bin/activate      # Linux

pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

# Запуск c Docker:

docker-compose up --build

### 1. Клонировать репозиторий

```bash
git clone <URL_репозитория>
cd <папка_проекта>
