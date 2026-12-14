#!/bin/bash
# TASK-05: Git push instructions
# ============================================
# Выполните эти команды в терминале:
# ============================================

# 1. Создать новую ветку
git checkout -b task-05-ui-improvements

# 2. Добавить все изменённые и новые файлы
git add machines/forms.py \
       machines/views.py \
       machines/urls.py \
       machines/templates/machines/form.html \
       machines/templates/machines/warehouse.html \
       machines/templates/machines/finished.html \
       machines/templates/machines/dashboard.html

# 3. Коммит
git commit -m "TASK-05: Add search, frontend CRUD forms for materials/parts, and clean up dashboard layout"

# 4. Пуш на GitHub
git push origin HEAD:task-05-ui-improvements

# 5. Создать Pull Request на GitHub:
#    Перейдите по ссылке:
#    https://github.com/YOUR_USERNAME/cnc-workshop-monitor2/compare/task-05-ui-improvements
