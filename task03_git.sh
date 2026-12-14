#!/bin/bash
# TASK-03: Git push instructions
# ============================================
# Выполните эти команды в терминале:
# ============================================

# 1. Создать новую ветку
git checkout -b task-03-master-dashboard

# 2. Добавить изменённые и новые файлы
git add machines/views.py machines/urls.py core/urls.py \
       machines/templates/machines/dashboard.html \
       machines/templates/machines/machine_detail.html

# 3. Коммит
git commit -m "TASK-03: Master dashboard header update, clickable cards, and machine detail view"

# 4. Пуш на GitHub
git push origin HEAD:task-03-master-dashboard

# 5. Создать Pull Request на GitHub:
#    Перейдите по ссылке:
#    https://github.com/YOUR_USERNAME/cnc-workshop-monitor2/compare/task-03-master-dashboard
