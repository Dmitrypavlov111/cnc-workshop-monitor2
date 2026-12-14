#!/bin/bash
# TASK-01: Setup script for Django backend
# Run this script to initialize the project

echo "=== TASK-01: Django Backend Setup ==="
echo ""

# Step 1: Install dependencies
echo "[1/5] Installing dependencies..."
pip install django djangorestframework
pip freeze > requirements.txt
echo "Dependencies installed."
echo ""

# Step 2: Run migrations
echo "[2/5] Running migrations..."
python manage.py migrate
echo "Migrations applied."
echo ""

# Step 3: Create superuser
echo "[3/5] Creating superuser..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin')
    print('Superuser created: admin / admin')
else:
    print('Superuser already exists.')
"
echo ""

# Step 4: Seed database with 9 machines
echo "[4/5] Seeding database with 9 machines..."
python manage.py shell -c "
from machines.models import Workshop, Machine
w, _ = Workshop.objects.get_or_create(name='Основной цех')
for i in range(1, 10):
    Machine.objects.get_or_create(
        number=i,
        defaults={'name': f'Станок {i:02d}', 'workshop': w}
    )
print(f'Workshops: {Workshop.objects.count()}')
print(f'Machines: {Machine.objects.count()}')
"
echo ""

# Step 5: Verify
echo "[5/5] Verifying setup..."
python manage.py check
echo ""

echo "=== Setup complete! ==="
echo "Run 'python manage.py runserver' to start the development server."
echo "Admin panel: http://127.0.0.1:8000/admin/"
echo "Login: admin / admin"
