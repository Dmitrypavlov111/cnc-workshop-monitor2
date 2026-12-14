# CNC Workshop Monitor

Мониторинг станков с ЧПУ в цеху. Django-бэкенд для управления станками и их статусами.

## Структура проекта

```
cnc-workshop-monitor/
├── core/                  # Django project settings
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── machines/              # Django app - управление станками
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
├── manage.py
├── requirements.txt
├── seed_data.py           # Скрипт наполнения БД
└── setup.sh              # Скрипт автоматической настройки
```

## Быстрый старт

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Настройка и наполнение базы данных

```bash
# Автоматическая настройка (миграции + суперпользователь + данные)
bash setup.sh

# Или вручную:
python manage.py migrate
python manage.py createsuperuser
python seed_data.py
```

### 3. Запуск сервера

```bash
python manage.py runserver
```

### 4. Доступ

- **Admin panel**: http://127.0.0.1:8000/admin/
- **Логин**: admin
- **Пароль**: admin

## Модели данных

### Workshop (Цех)
- `name` — Название цеха

### Machine (Станок)
- `number` — Номер станка (уникальный)
- `name` — Название станка
- `status` — Статус (WORKING / IDLE / FAULT / OFF)
- `workshop` — Цех (FK)

## Начальные данные

При запуске `setup.sh` или `seed_data.py` создаются:
- 1 цех: "Основной цех"
- 9 станков: Станок 01 — Станок 09

## Технологии

- Python 3.10+
- Django 5.1
- Django REST Framework 3.15
- SQLite (по умолчанию)
