"""
Скрипт для наполнения базы данных начальными данными.
Запуск: python manage.py shell < seed_data.py
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

from django.contrib.auth import get_user_model
from machines.models import Workshop, Machine

# Создание суперпользователя
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print("Superuser 'admin' created successfully.")
else:
    print("Superuser 'admin' already exists.")

# Создание цеха
workshop, created = Workshop.objects.get_or_create(name='Основной цех')
if created:
    print(f"Workshop '{workshop.name}' created.")
else:
    print(f"Workshop '{workshop.name}' already exists.")

# Создание 9 станков
for i in range(1, 10):
    machine, created = Machine.objects.get_or_create(
        number=i,
        defaults={
            'name': f'Станок {i:02d}',
            'workshop': workshop,
            'status': 'OFF'
        }
    )
    if created:
        print(f"Machine '{machine.name}' created.")
    else:
        print(f"Machine '{machine.name}' already exists.")

print("\nDatabase seeding completed!")
print(f"Total workshops: {Workshop.objects.count()}")
print(f"Total machines: {Machine.objects.count()}")
