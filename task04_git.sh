#!/bin/bash
# TASK-04: Git push instructions
# ============================================
# Выполните эти команды в терминале:
# ============================================

# 1. Создать новую ветку
git checkout -b task-04-warehouse-architecture

# 2. Добавить все изменённые и новые файлы
git add machines/models.py \
       machines/admin.py \
       machines/views.py \
       machines/urls.py \
       machines/migrations/0002_add_warehouse_models.py \
       machines/migrations/0003_seed_base_materials.py \
       machines/templates/machines/base.html \
       machines/templates/machines/dashboard.html \
       machines/templates/machines/machine_detail.html \
       machines/templates/machines/warehouse.html \
       machines/templates/machines/finished.html

# 3. Коммит
git commit -m "TASK-04: Add warehouse models (materials, parts, FG), scrap tracking, and master UI tabs"

# 4. Пуш на GitHub
git push origin HEAD:task-04-warehouse-architecture

# 5. Создать Pull Request на GitHub:
#    Перейдите по ссылке:
#    https://github.com/YOUR_USERNAME/cnc-workshop-monitor2/compare/task-04-warehouse-architecture
