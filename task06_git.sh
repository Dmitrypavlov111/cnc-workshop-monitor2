#!/bin/bash
# TASK-06.1: Git push instructions
# ============================================
# Выполните эти команды в терминале:
# ============================================

# 1. Создать новую ветку
git checkout -b task-06-edit-material

# 2. Добавить все изменённые и новые файлы
git add machines/views.py \
       machines/urls.py \
       machines/templates/machines/edit_material.html \
       machines/templates/machines/warehouse.html

# 3. Коммит
git commit -m "TASK-06.1: Add edit material functionality"

# 4. Пуш на GitHub
git push origin HEAD:task-06-edit-material

# 5. Создать Pull Request на GitHub:
#    Перейдите по ссылке:
#    https://github.com/YOUR_USERNAME/cnc-workshop-monitor2/compare/task-06-edit-material
