#!/bin/bash
# TASK-02: Проверка и запуск
echo "=== TASK-02: Проверка Django ==="
python manage.py check
echo ""
echo "=== Запуск сервера ==="
echo "Откройте http://127.0.0.1:8000/ в браузере"
python manage.py runserver
